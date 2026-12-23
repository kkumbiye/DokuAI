"""
Identity Serializers

Serializers for identity models.
"""

from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from ..models import User, UserSession, APIKey


class UserSerializer(serializers.ModelSerializer):
    """
    User serializer.
    """
    full_name = serializers.CharField(read_only=True)
    business_name = serializers.CharField(source="business.name", read_only=True)
    branch_name = serializers.CharField(source="branch.name", read_only=True)

    class Meta:
        model = User
        fields = [
            "id", "email", "first_name", "last_name", "full_name",
            "phone", "avatar", "timezone", "language",
            "is_active", "is_staff", "date_joined", "last_login",
            "last_login_ip", "business", "business_name", "branch", "branch_name",
        ]
        read_only_fields = ["id", "date_joined", "last_login", "last_login_ip", "is_staff"]
        extra_kwargs = {
            "password": {"write_only": True},
        }


class UserCreateSerializer(serializers.ModelSerializer):
    """
    User creation serializer.
    """
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "password", "password_confirm", "phone", "timezone", "language"]

    def validate(self, attrs):
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password_confirm": "Passwords do not match"})
        return attrs

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email already exists")
        return value.lower()

    def create(self, validated_data):
        validated_data.pop("password_confirm")
        password = validated_data.pop("password")
        user = User.objects.create_user(password=password, **validated_data)
        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    """
    User update serializer.
    """
    class Meta:
        model = User
        fields = ["first_name", "last_name", "phone", "avatar", "timezone", "language"]


class UserSessionSerializer(serializers.ModelSerializer):
    """
    User session serializer.
    """
    class Meta:
        model = UserSession
        fields = ["id", "session_key", "ip_address", "user_agent", "created_at", "last_activity", "expired_at"]
        read_only_fields = fields


class APIKeySerializer(serializers.ModelSerializer):
    """
    API key serializer.
    """
    full_key = serializers.CharField(read_only=True)  # Only returned on create

    class Meta:
        model = APIKey
        fields = ["id", "name", "key_prefix", "scopes", "is_active", "last_used", "expires_at", "created_at", "full_key"]
        read_only_fields = ["id", "key_prefix", "last_used", "created_at", "full_key"]

    def create(self, validated_data):
        import secrets
        import hashlib

        # Generate API key
        full_key = f"doku_{secrets.token_urlsafe(32)}"
        key_prefix = full_key[:8]
        key_hash = hashlib.sha256(full_key.encode()).hexdigest()

        api_key = APIKey.objects.create(
            key_prefix=key_prefix,
            key_hash=key_hash,
            full_key=full_key,  # Only stored temporarily for response
            **validated_data
        )

        # Store full key for response
        api_key.full_key = full_key
        return api_key