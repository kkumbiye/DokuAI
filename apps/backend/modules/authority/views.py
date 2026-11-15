"""Approval API."""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from doku_platform.api.exceptions import BusinessContextRequired
from doku_platform.api.views import DokuMixin
from modules.authority import selectors as authority
from modules.identity.models import ApprovalRecord
from modules.identity.serializers import ApprovalDecisionSerializer, ApprovalRecordSerializer


class ApprovalViewSet(DokuMixin, GenericViewSet):
    serializer_class = ApprovalRecordSerializer
    required_permission = "approvals.view"
    queryset = ApprovalRecord.objects.all()

    def get_queryset(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return ApprovalRecord.objects.filter(business_id=context.business_id)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        decision = request.query_params.get("decision")
        if decision:
            queryset = queryset.filter(decision=decision)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        approval = self.get_object()
        return Response(self.get_serializer(approval).data)

    def post_decision(self, request, pk=None):
        approval = self.get_object()
        context = self.business_context
        serializer = ApprovalDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        approval = authority.decide(
            approval=approval,
            actor=request.user,
            decision=serializer.validated_data["decision"],
            comments=serializer.validated_data.get("comments", ""),
            actor_permissions=context.permissions,
        )
        return Response(self.get_serializer(approval).data, status=status.HTTP_200_OK)
