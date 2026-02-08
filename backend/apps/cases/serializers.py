from rest_framework import serializers
from apps.users.models import User
from apps.cases.models import Case, CaseStatusHistory, CaseNote

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'phone_number', 
                  'organization', 'role', 'is_verified', 'created_at']
        read_only_fields = ['id', 'created_at', 'is_verified']


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'password', 
                  'password_confirm', 'phone_number', 'organization', 'role']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Passwords do not match")
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class CaseSerializer(serializers.ModelSerializer):
    submitter = UserSerializer(read_only=True)
    assigned_to = UserSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    case_type_display = serializers.CharField(source='get_case_type_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)

    class Meta:
        model = Case
        fields = ['id', 'case_number', 'title', 'case_type', 'case_type_display',
                  'description', 'status', 'status_display', 'priority', 'priority_display',
                  'submitter', 'assigned_to', 'parties_involved', 'affected_market',
                  'estimated_damage', 'submission_date', 'due_date', 'resolution_date',
                  'is_public', 'requires_urgent_attention']
        read_only_fields = ['id', 'case_number', 'submission_date']


class CaseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Case
        fields = ['title', 'case_type', 'description', 'parties_involved', 
                  'affected_market', 'estimated_damage']


class CaseStatusHistorySerializer(serializers.ModelSerializer):
    changed_by = UserSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = CaseStatusHistory
        fields = ['id', 'status', 'status_display', 'changed_by', 'notes', 'created_at']


class CaseNoteSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = CaseNote
        fields = ['id', 'content', 'author', 'is_internal', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
