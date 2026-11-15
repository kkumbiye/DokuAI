"""Configuration API views: business, POS, printing and user preferences."""

from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from doku_platform.api.views import DokuMixin
from modules.configuration import services
from modules.configuration.serializers import SettingValuesSerializer


class SettingsView(DokuMixin, APIView):
    """Read and write a group of business settings as one dictionary."""

    prefixes: tuple[str, ...] = ()

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            self.required_permission = "configuration.view"
        else:
            self.required_permission = "configuration.update"
        return super().get_permissions()

    def get(self, request):
        return Response(services.get_settings(self.business, prefixes=self.prefixes))

    def patch(self, request):
        serializer = SettingValuesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        values = services.set_settings(
            self.business, serializer.validated_data["values"], actor=request.user
        )
        return Response(values)


class BusinessSettingsView(SettingsView):
    prefixes = ()


class PosSettingsView(SettingsView):
    prefixes = ("pos.",)


class PrintingSettingsView(SettingsView):
    prefixes = ("printing.",)


class PreferenceView(DokuMixin, APIView):
    """Read and write the current user's preferences."""

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            self.required_permission = "configuration.view"
        else:
            self.required_permission = "configuration.update"
        return super().get_permissions()

    def get(self, request):
        return Response(services.get_preferences(request.user))

    def patch(self, request):
        serializer = SettingValuesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        values = services.set_preferences(
            request.user, serializer.validated_data["values"]
        )
        return Response(values)
