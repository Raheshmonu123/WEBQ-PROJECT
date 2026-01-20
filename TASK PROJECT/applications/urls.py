from django.urls import path
from .views import (
    UniversityListView,
    UniversityFieldsView,
    ApplicationSubmitView,
    ApplicationSubmissionDetailView,
)

app_name = 'applications'

urlpatterns = [
    
    path('universities/', UniversityListView.as_view(), name='university-list'),
    path('universities/<int:university_id>/fields/', UniversityFieldsView.as_view(), name='university-fields'),
    
    
    path('applications/submit/', ApplicationSubmitView.as_view(), name='application-submit'),
    path('applications/<int:submission_id>/', ApplicationSubmissionDetailView.as_view(), name='application-detail'),
]
