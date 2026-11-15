"""Read-side queries for configuration."""

from django.db.models import Q

from modules.configuration.models import BusinessSetting, UserPreference


def settings_for_business(business_id, prefixes=None):
    queryset = BusinessSetting.objects.filter(business_id=business_id)
    if prefixes:
        condition = Q()
        for prefix in prefixes:
            condition |= Q(setting_key__startswith=prefix)
        queryset = queryset.filter(condition)
    return queryset.order_by("setting_key")


def setting_for_key(business_id, key):
    return BusinessSetting.objects.filter(
        business_id=business_id, setting_key=key
    ).first()


def preferences_for_user(user):
    user_id = getattr(user, "id", user)
    return UserPreference.objects.filter(user_id=user_id).order_by("preference_key")


def integration_configurations(business_id):
    from modules.configuration.models import IntegrationConfiguration

    return IntegrationConfiguration.objects.filter(
        business_id=business_id
    ).order_by("provider_code")
