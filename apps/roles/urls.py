from django.urls import path
from . import views

urlpatterns = [
    # Public role endpoints
    path('', views.RoleListView.as_view(), name='role-list'),
    path('default/', views.DefaultRoleView.as_view(), name='role-default'),
    path('<slug:slug>/', views.RoleDetailView.as_view(), name='role-detail'),
    path('<slug:slug>/full-profile/', views.RoleFullProfileView.as_view(), name='role-full-profile'),
    
    # Role-filtered content
    path('<slug:slug>/skills/', views.RoleSkillsView.as_view(), name='role-skills'),
    path('<slug:slug>/projects/', views.RoleProjectsView.as_view(), name='role-projects'),
    path('<slug:slug>/experience/', views.RoleExperiencesView.as_view(), name='role-experience'),
    path('<slug:slug>/certifications/', views.RoleCertificationsView.as_view(), name='role-certifications'),
    
    # Admin endpoints
    path('visibility/', views.ToggleVisibilityView.as_view(), name='toggle-visibility'),
    path('<slug:slug>/associate/', views.BulkAssociateView.as_view(), name='bulk-associate'),
]
