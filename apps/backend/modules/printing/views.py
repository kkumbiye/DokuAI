"""Printing API views. Thin: parse, delegate, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from modules.printing import selectors, services
from modules.printing.models import (
    PrintingJob,
    PrintingJobFile,
    PrintingProductionRecord,
    PrintingQualityCheck,
    PrintingQuotation,
)
from modules.printing.serializers import (
    JobAssignSerializer,
    JobFileAttachSerializer,
    JobFileSerializer,
    JobTransitionSerializer,
    PrintingJobCreateSerializer,
    PrintingJobSerializer,
    PrintingJobUpdateSerializer,
    ProductionRecordSerializer,
    QualityCheckCreateSerializer,
    QualityCheckSerializer,
    QuotationCreateSerializer,
    QuotationDecisionSerializer,
    QuotationSerializer,
)


class PrintingJobViewSet(DokuViewSet):
    serializer_class = PrintingJobSerializer
    required_permission = "printing.view"
    permission_map = {
        "create": "printing.create",
        "update": "printing.update",
        "partial_update": "printing.update",
        "assign": "printing.assign",
        "transition": "printing.update",
        "complete": "printing.complete",
        "quality_checks_create": "printing.update",
        "files_create": "printing.create",
    }
    queryset = PrintingJob.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.jobs_for(
            self.business,
            status=params.get("status"),
            priority=params.get("priority"),
            assigned_to=params.get("assigned_to"),
            customer=params.get("customer"),
            branch=params.get("branch"),
            search=params.get("search"),
        )

    def retrieve(self, request, *args, **kwargs):
        job = selectors.get_job(self.business, kwargs["pk"])
        return Response(PrintingJobSerializer(job).data)

    def create(self, request, *args, **kwargs):
        serializer = PrintingJobCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        specification = data.pop("specification", None)
        job = services.create_job(
            business=self.business, received_by=request.user, **data,
            specification=specification,
        )
        return Response(
            PrintingJobSerializer(selectors.get_job(self.business, job.pk)).data,
            status=status.HTTP_201_CREATED,
        )

    def partial_update(self, request, *args, **kwargs):
        job = self.get_object()
        serializer = PrintingJobUpdateSerializer(job, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        job = services.update_job(job, **serializer.validated_data)
        return Response(PrintingJobSerializer(job).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def assign(self, request, pk=None):
        job = self.get_object()
        serializer = JobAssignSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from modules.identity.models import User

        technician = User.objects.get(pk=serializer.validated_data["assigned_to"])
        job = services.assign_job(job, technician=technician, actor=request.user)
        return Response(PrintingJobSerializer(job).data)

    @action(detail=True, methods=["post"])
    def transition(self, request, pk=None):
        job = self.get_object()
        serializer = JobTransitionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        job = services.transition_job(
            job,
            serializer.validated_data["new_status"],
            actor=request.user,
            notes=serializer.validated_data.get("notes", ""),
        )
        return Response(PrintingJobSerializer(job).data)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        job = self.get_object()
        job = services.complete_job(job, actor=request.user)
        return Response(PrintingJobSerializer(job).data)

    @action(detail=True, methods=["get", "post"], url_path="quality-checks")
    def quality_checks(self, request, pk=None):
        if request.method == "GET":
            checks = PrintingQualityCheck.objects.filter(job_id=pk).order_by("-created_at")
            return Response(QualityCheckSerializer(checks, many=True).data)
        job = self.get_object()
        serializer = QualityCheckCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        check = services.add_quality_check(
            job, actor=request.user, **serializer.validated_data
        )
        return Response(QualityCheckSerializer(check).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["get", "post"], url_path="files")
    def files(self, request, pk=None):
        if request.method == "GET":
            files = PrintingJobFile.objects.filter(job_id=pk).select_related("file_reference")
            return Response(JobFileSerializer(files, many=True).data)
        job = self.get_object()
        serializer = JobFileAttachSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from modules.documents.models import FileReference

        reference = FileReference.objects.get(
            pk=serializer.validated_data["file_reference"], business=self.business
        )
        job_file = services.attach_file(
            job,
            file_reference=reference,
            actor=request.user,
            file_role=serializer.validated_data.get("file_role", "Artwork"),
        )
        return Response(JobFileSerializer(job_file).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["get"], url_path="production")
    def production(self, request, pk=None):
        records = PrintingProductionRecord.objects.filter(job_id=pk).order_by("-created_at")
        return Response(ProductionRecordSerializer(records, many=True).data)


class PrintingQuotationViewSet(DokuViewSet):
    serializer_class = QuotationSerializer
    required_permission = "printing.view"
    permission_map = {"create": "printing.create", "approve": "printing.approve"}
    queryset = PrintingQuotation.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.quotations_for(
            self.business,
            job=params.get("job"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = QuotationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        job = selectors.get_job(self.business, str(data.pop("job")))
        quotation = services.create_quotation(job, actor=request.user, **data)
        return Response(QuotationSerializer(quotation).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        quotation = self.get_object()
        serializer = QuotationDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        quotation = services.approve_quotation(
            quotation,
            actor=request.user,
            decision=serializer.validated_data["decision"],
            reason=serializer.validated_data.get("reason", ""),
        )
        return Response(QuotationSerializer(quotation).data)
