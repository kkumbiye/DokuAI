"""
Authentication Serializers

Serializers for authentication endpoints.
"""

from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom token serializer with additional user info.
    """

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token["email"] = user.email
        token["name"] = user.get_full_name() or user.username
        if hasattr(user, "business") and user.business:
            token["business_id"] = str(user.business.id)
            token["business_name"] = user.business.name
        if hasattr(user, "branch") and user.branch:
            token["branch_id"] = str(user.branch.id)
            token["branch_name"] = user.branch.name

        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        # Add user object to serializer for use in view
        self.user = self.user

        return data


class RegisterSerializer(serializers.ModelSerializer):
    """
    User registration serializer.
    """
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)
    business_name = serializers.CharField(max_length=255)

    class Meta:
        model = User
        fields = ["email", "password", "password_confirm", "first_name", "last_name", "business_name"]

    def validate(self, attrs):
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password_confirm": "Passwords do not match"})
        return attrs

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email already exists")
        return value.lower()

    def create(self, validated_data):
        # Remove confirm password
        validated_data.pop("password_confirm")
        business_name = validated_data.pop("business_name")

        # Create user
        user = User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
        )

        # Create business and associate user
        # TODO: Import and use OrganisationService
        from doku_backend.modules.organisation.models import Business, Branch

        business = Business.objects.create(
            name=business_name,
            owner=user,
        )

        branch = Branch.objects.create(
            business=business,
            name="Main Branch",
            is_main=True,
        )

        user.business = business
        user.branch = branch
        user.save()

        return user


class UserSerializer(serializers.ModelSerializer):
    """
    User serializer.
    """
    business_name = serializers.CharField(source="business.name", read_only=True)
    branch_name = serializers.CharField(source="branch.name", read_only=True)

    class Meta:
        model = User
        fields = [
            "id", "email", "first_name", "last_name", "full_name",
            "is_active", "is_staff", "date_joined", "last_login",
            "business", "business_name", "branch", "branch_name",
        ]
        read_only_fields = ["id", "date_joined", "last_login", "is_staff"]


class ChangePasswordSerializer(serializers.Serializer):
    """
    Change password serializer.
    """
    current_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
    new_password_confirm = serializers.CharField(required=True)

    def validate(self, attrs):
        if attrs["new_password"] != attrs["new_password_confirm"]:
            raise serializers.ValidationError({"new_password_confirm": "Passwords do not match"})

        user = self.context["request"].user
        if not user.check_password(attrs["current_password"]):
            raise serializers.ValidationError({"current_password": "Current password is incorrect"})

        return attrs


class PasswordResetRequestSerializer(serializers.Serializer):
    """
    Password reset request serializer.
    """
    email = serializers.EmailField(required=True)


class PasswordResetVerifySerializer(serializers.Serializer):
    """
    Password reset verify serializer.
    """
    token = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
    new_password_confirm = serializers.CharField(required=True)

    def validate(self, attrs):
        if attrs["new_password"] != attrs["new_password_confirm"]:
            raise serializers.ValidationError({"new_password_confirm": "Passwords do not match"})
        return attrs