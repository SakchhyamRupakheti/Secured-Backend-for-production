from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    

    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    confirm_password = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password",
            "confirm_password"
        ]

    def validate_email(self, value):

        value = value.strip().lower()

        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "An account with this email already exists."
            )

        return value

    def validate(self, data):

        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError({
                "confirm_password": "Passwords do not match."
            })

        return data

    def create(self, validated_data):

        validated_data.pop("confirm_password")

        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user

    def to_internal_value(self, data):

        allowed_fields = set(self.fields.keys())

        received_fields = set(data.keys())

        unexpected_fields = received_fields - allowed_fields

        if unexpected_fields:
            raise serializers.ValidationError({
            field: "This field is not allowed."
            for field in unexpected_fields
        })

        return super().to_internal_value(data)

class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "is_verified",
            "created_at"
        ]

        read_only_fields = [
            "id",
            "email",
            "is_verified",
            "created_at"
        ]