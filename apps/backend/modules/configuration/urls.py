from django.urls import path

from modules.configuration.views import (
    BusinessSettingsView,
    PosSettingsView,
    PreferenceView,
    PrintingSettingsView,
)

urlpatterns = [
    path("configuration/business/", BusinessSettingsView.as_view(), name="configuration-business"),
    path("configuration/pos/", PosSettingsView.as_view(), name="configuration-pos"),
    path(
        "configuration/printing/",
        PrintingSettingsView.as_view(),
        name="configuration-printing",
    ),
    path(
        "configuration/preferences/",
        PreferenceView.as_view(),
        name="configuration-preferences",
    ),
]
