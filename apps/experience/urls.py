from django.urls import path
from .views import ExperienceListView, EducationListView, TimelineView

urlpatterns = [
    path('', ExperienceListView.as_view(), name='experience-list'),
    path('education/', EducationListView.as_view(), name='education-list'),
    path('timeline/', TimelineView.as_view(), name='timeline'),
]
