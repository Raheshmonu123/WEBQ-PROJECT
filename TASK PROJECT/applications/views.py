from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from django.shortcuts import get_object_or_404
from django.core.exceptions import ValidationError

from .models import (
    University, 
    ApplicationField, 
    ApplicationSubmission, 
    ApplicationFieldValue
)
from .serializers import (
    UniversitySerializer,
    ApplicationFieldDetailSerializer,
    ApplicationSubmissionSerializer,
    DynamicApplicationSubmitSerializer
)


class UniversityListView(ListAPIView):
    
    queryset = University.objects.all()
    serializer_class = UniversitySerializer


class UniversityFieldsView(APIView):
    
    def get(self, request, university_id):
        
        try:
            university = University.objects.get(id=university_id)
        except University.DoesNotExist:
            return Response(
                {'error': 'University not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        fields = ApplicationField.objects.filter(university=university).order_by('order', 'id')
        serializer = ApplicationFieldDetailSerializer(fields, many=True)
        
        return Response({
            'university_id': university.id,
            'university_name': university.name,
            'fields': serializer.data
        }, status=status.HTTP_200_OK)


class ApplicationSubmitView(APIView):
    
    def post(self, request):
        
        try:
           
            university_id = request.data.get('university_id')
            
            
            import json
            field_values = {}
            files = {}

            
            for key, value in request.data.items():
                if key not in ['university_id'] and not isinstance(value, request.FILES.__class__):
                    try:
                        field_values[key] = json.loads(value) if isinstance(value, str) else value
                    except (json.JSONDecodeError, TypeError):
                        field_values[key] = value

            
            for key, file_obj in request.FILES.items():
                files[key] = file_obj

            
            serializer = DynamicApplicationSubmitSerializer(data={
                'university_id': university_id,
                'field_values': field_values,
                'files': files
            })

            if not serializer.is_valid():
                return Response(
                    {'errors': serializer.errors},
                    status=status.HTTP_400_BAD_REQUEST
                )

            
            submission = serializer.save()

            
            response_serializer = ApplicationSubmissionSerializer(submission)
            return Response(
                {
                    'message': 'Application submitted successfully',
                    'submission': response_serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ApplicationSubmissionDetailView(APIView):
    
    def get(self, request, submission_id):
        
        try:
            submission = ApplicationSubmission.objects.get(id=submission_id)
        except ApplicationSubmission.DoesNotExist:
            return Response(
                {'error': 'Submission not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ApplicationSubmissionSerializer(submission)
        return Response(serializer.data, status=status.HTTP_200_OK)
