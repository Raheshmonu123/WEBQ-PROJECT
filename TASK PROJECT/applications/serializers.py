from rest_framework import serializers
from .models import (
    University, 
    ApplicationField, 
    ApplicationSubmission, 
    ApplicationFieldValue
)


class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        fields = ['id', 'name', 'location', 'created_at']
        read_only_fields = ['created_at']


class ApplicationFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationField
        fields = [
            'id', 
            'university',
            'label', 
            'field_name',
            'field_type',
            'is_required',
            'options',
            'file_types',
            'max_file_size',
            'order'
        ]


class ApplicationFieldValueSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationFieldValue
        fields = [
            'id',
            'submission',
            'application_field',
            'value',
            'file'
        ]


class ApplicationSubmissionSerializer(serializers.ModelSerializer):
    field_values = ApplicationFieldValueSerializer(many=True, read_only=True)

    class Meta:
        model = ApplicationSubmission
        fields = ['id', 'university', 'submitted_at', 'field_values']
        read_only_fields = ['submitted_at', 'field_values']


class ApplicationFieldDetailSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = ApplicationField
        fields = [
            'id',
            'label',
            'field_name',
            'field_type',
            'is_required',
            'options',
            'file_types',
            'max_file_size',
            'order'
        ]


class DynamicApplicationSubmitSerializer(serializers.Serializer):
    
    university_id = serializers.IntegerField()
    field_values = serializers.DictField(child=serializers.JSONField(), allow_null=True)
    files = serializers.DictField(child=serializers.FileField(), required=False)

    def validate(self, data):
        
        university_id = data.get('university_id')
        field_values = data.get('field_values', {})
        files = data.get('files', {})

        try:
            university = University.objects.get(id=university_id)
        except University.DoesNotExist:
            raise serializers.ValidationError("University not found")

        application_fields = ApplicationField.objects.filter(university=university)
        field_dict = {f.field_name: f for f in application_fields}

       
        for field in application_fields:
            if field.is_required and field.field_name not in field_values and field.field_name not in files:
                raise serializers.ValidationError(
                    f"Required field '{field.label}' is missing"
                )

       
        for field_name, field_obj in field_dict.items():
            if field_name not in field_values and field_name not in files:
                continue

            if field_obj.field_type == 'file':
                if field_name in files:
                    file_obj = files[field_name]
                    self._validate_file(file_obj, field_obj)
            else:
                if field_name in field_values:
                    value = field_values[field_name]
                    self._validate_field_value(value, field_obj)

        return data

    def _validate_file(self, file_obj, field_obj):
        
       
        if field_obj.max_file_size:
            file_size_mb = file_obj.size / (1024 * 1024)
            if file_size_mb > field_obj.max_file_size:
                raise serializers.ValidationError(
                    f"File size exceeds maximum of {field_obj.max_file_size}MB for field '{field_obj.label}'"
                )

      
        if field_obj.file_types:
            file_name = file_obj.name.lower()
            file_ext = file_name.split('.')[-1] if '.' in file_name else ''
            allowed_extensions = [ext.lower().strip('.') for ext in field_obj.file_types]
            if file_ext not in allowed_extensions:
                raise serializers.ValidationError(
                    f"File type '.{file_ext}' not allowed for field '{field_obj.label}'. Allowed types: {', '.join(allowed_extensions)}"
                )

    def _validate_field_value(self, value, field_obj):
        
        if value is None or value == '':
            if field_obj.is_required:
                raise serializers.ValidationError(
                    f"Field '{field_obj.label}' is required"
                )
            return

        if field_obj.field_type == 'email':
            
            if '@' not in str(value) or '.' not in str(value):
                raise serializers.ValidationError(
                    f"Invalid email format for field '{field_obj.label}'"
                )

        elif field_obj.field_type == 'number':
            try:
                float(value)
            except (ValueError, TypeError):
                raise serializers.ValidationError(
                    f"Invalid number format for field '{field_obj.label}'"
                )

        elif field_obj.field_type == 'select':
            if field_obj.options:
                allowed_values = field_obj.options
                if isinstance(allowed_values, dict):
                    allowed_values = allowed_values.keys()
                if value not in allowed_values:
                    raise serializers.ValidationError(
                        f"Invalid selection '{value}' for field '{field_obj.label}'"
                    )

        elif field_obj.field_type == 'date':
            
            try:
                from datetime import datetime
                datetime.fromisoformat(str(value))
            except (ValueError, TypeError):
                raise serializers.ValidationError(
                    f"Invalid date format for field '{field_obj.label}'. Use YYYY-MM-DD format"
                )

    def create(self, validated_data):
       
        university_id = validated_data['university_id']
        field_values = validated_data.get('field_values', {})
        files = validated_data.get('files', {})

        university = University.objects.get(id=university_id)

        
        submission = ApplicationSubmission.objects.create(university=university)

        
        application_fields = ApplicationField.objects.filter(university=university)
        
        for app_field in application_fields:
            field_value = None
            file_obj = None

            if app_field.field_name in field_values:
                field_value = field_values[app_field.field_name]
            
            if app_field.field_name in files:
                file_obj = files[app_field.field_name]

            if field_value or file_obj:
                ApplicationFieldValue.objects.create(
                    submission=submission,
                    application_field=app_field,
                    value=field_value,
                    file=file_obj
                )

        return submission
