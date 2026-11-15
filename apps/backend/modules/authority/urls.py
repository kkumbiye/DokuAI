from django.urls import path

from modules.authority.views import ApprovalViewSet

urlpatterns = [
    path("approvals/", ApprovalViewSet.as_view({"get": "list"}), name="approval-list"),
    path(
        "approvals/<uuid:pk>/",
        ApprovalViewSet.as_view({"get": "retrieve"}),
        name="approval-detail",
    ),
    path(
        "approvals/<uuid:pk>/decision/",
        ApprovalViewSet.as_view({"post": "post_decision"}),
        name="approval-decision",
    ),
]
