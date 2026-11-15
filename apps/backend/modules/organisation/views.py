"""Organisation API views."""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from doku_platform.api.exceptions import BusinessContextRequired
from doku_platform.api.views import DokuMixin, DokuViewSet
from modules.organisation import selectors, services
from modules.organisation.models import Branch, Business, Department
from modules.organisation.serializers import (
    BranchSerializer,
    BusinessSerializer,
    DepartmentSerializer,
)


class BusinessViewSet(DokuMixin, GenericViewSet):
    """Business records are scoped by membership, not by a business header."""

    serializer_class = BusinessSerializer
    required_permission = "organisation.manage"
    queryset = Business.objects.all().order_by("name")

    def get_permissions(self):
        if self.action in {"list", "retrieve"}:
            self.required_permission = "organisation.view"
        return super().get_permissions()

    def get_queryset(self):
        request = self.request
        context = getattr(request, "doku_context", None)
        if context is not None:
            return Business.objects.filter(pk=context.business_id)
        return selectors.businesses_for_user(request.user)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        business = services.create_business(**serializer.validated_data)
        return Response(
            self.get_serializer(business).data, status=status.HTTP_201_CREATED
        )

    def partial_update(self, request, *args, **kwargs):
        business = self.get_object()
        serializer = self.get_serializer(business, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        business = services.update_business(business, **serializer.validated_data)
        return Response(self.get_serializer(business).data)


class BranchViewSet(DokuViewSet):
    serializer_class = BranchSerializer
    required_permission = "organisation.view"
    permission_map = {"create": "organisation.manage", "partial_update": "organisation.manage"}
    queryset = Branch.objects.all()

    def get_queryset(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return Branch.objects.filter(business_id=context.business_id).order_by("branch_code")

    def perform_create(self, serializer):
        business = self.business
        branch = services.create_branch(business=business, **serializer.validated_data)
        serializer.instance = branch

    def perform_update(self, serializer):
        services.update_branch(serializer.instance, **serializer.validated_data)


class DepartmentViewSet(DokuViewSet):
    serializer_class = DepartmentSerializer
    required_permission = "organisation.view"
    permission_map = {"create": "organisation.manage", "partial_update": "organisation.manage"}
    queryset = Department.objects.all()

    def get_queryset(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return Department.objects.filter(business_id=context.business_id).order_by("name")

    def perform_create(self, serializer):
        department = services.create_department(
            business=self.business, **serializer.validated_data
        )
        serializer.instance = department

    def perform_update(self, serializer):
        services.update_department(serializer.instance, **serializer.validated_data)
