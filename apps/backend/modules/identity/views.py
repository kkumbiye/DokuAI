"""Identity API views: authentication, current user, users, roles."""

from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from doku_platform.api.exceptions import BusinessContextRequired, DokuAPIError, ErrorCode
from doku_platform.api.views import DokuMixin, DokuViewSet
from modules.identity import selectors, services
from modules.identity.models import Role, User
from modules.identity.serializers import (
    MembershipSerializer,
    PermissionSerializer,
    RolePermissionUpdateSerializer,
    RoleSerializer,
    UserCreateSerializer,
    UserSerializer,
)


class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(request, username=username, password=password)
        if user is None or not user.is_active:
            raise DokuAPIError(
                "The username or password is incorrect.",
                code="AUTHENTICATION_FAILED",
                status_code=401,
            )
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                "access_token": str(refresh.access_token),
                "refresh_token": str(refresh),
                "expires_in": int(refresh.access_token.lifetime.total_seconds()),
            }
        )


class RefreshView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        raw = request.data.get("refresh_token")
        if not raw:
            raise DokuAPIError(
                "A refresh token is required.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
            )
        try:
            refresh = RefreshToken(raw)
        except TokenError as exc:
            raise DokuAPIError(
                "The refresh token is invalid or expired.",
                code="AUTHENTICATION_FAILED",
                status_code=401,
                details={"reason": str(exc)},
            ) from exc
        return Response(
            {
                "access_token": str(refresh.access_token),
                "expires_in": int(refresh.access_token.lifetime.total_seconds()),
            }
        )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        raw = request.data.get("refresh_token")
        if raw:
            try:
                RefreshToken(raw).blacklist()
            except (TokenError, AttributeError):
                pass
        return Response(status=status.HTTP_204_NO_CONTENT)


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)


class MyBusinessesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        memberships = selectors.memberships_for_user(request.user)
        return Response(MembershipSerializer(memberships, many=True).data)


class MyPermissionsView(DokuMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        context = getattr(request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        permissions = sorted(context.permissions)
        roles = []
        membership = selectors.active_membership(context.business_id, request.user)
        if membership is not None:
            roles = [
                assignment.role.name
                for assignment in membership.role_assignments.filter(status="active").select_related(
                    "role"
                )
            ]
        return Response(
            {
                "business_id": str(context.business_id),
                "branch_id": str(context.branch_id) if context.branch_id else None,
                "permissions": permissions,
                "roles": roles,
            }
        )


class PermissionCatalogueView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from modules.identity.models import Permission

        return Response(PermissionSerializer(Permission.objects.all(), many=True).data)


class UserViewSet(DokuViewSet):
    serializer_class = UserSerializer
    required_permission = "users.view"
    permission_map = {
        "create": "users.create",
        "partial_update": "users.update",
        "update": "users.update",
    }
    queryset = User.objects.all()

    def get_queryset(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return selectors.users_for_business(context.business_id).order_by("username")

    def create(self, request, *args, **kwargs):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        roles = data.pop("roles", [])
        user = services.create_user(
            business=self.business, assigned_by=request.user, **data
        )
        if roles:
            services.add_membership(
                user=user, business=self.business, role_names=roles, assigned_by=request.user
            )
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        user = services.update_user(user, **serializer.validated_data)
        return Response(self.get_serializer(user).data)


class RoleViewSet(DokuViewSet):
    serializer_class = RoleSerializer
    required_permission = "roles.view"
    permission_map = {
        "create": "roles.create",
        "partial_update": "roles.update",
        "update": "roles.update",
        "permissions": "roles.view",
    }
    queryset = Role.objects.all()

    def get_queryset(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return selectors.roles_for_business(context.business_id)

    def create(self, request, *args, **kwargs):
        serializer = RoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        role = services.create_role(
            business=self.business, **serializer.validated_data
        )
        return Response(RoleSerializer(role).data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, *args, **kwargs):
        role = self.get_object()
        if role.is_system_role:
            raise DokuAPIError(
                "System roles cannot be renamed.",
                code=ErrorCode.CONFLICT,
                status_code=409,
            )
        serializer = RoleSerializer(role, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for key, value in serializer.validated_data.items():
            setattr(role, key, value)
        role.save()
        return Response(RoleSerializer(role).data)

    @action(detail=True, methods=["get", "put"], url_path="permissions")
    def permissions(self, request, pk=None):
        role = self.get_object()
        if request.method == "PUT":
            if self.business_context.can("roles.manage_permissions") is False:
                raise DokuAPIError(
                    "You cannot change role permissions.",
                    code=ErrorCode.INSUFFICIENT_PERMISSION,
                    status_code=403,
                )
            serializer = RolePermissionUpdateSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            services.set_role_permissions(
                role=role, permission_codes=serializer.validated_data["permissions"]
            )
        return Response(RoleSerializer(role).data)
