from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from django.shortcuts import get_object_or_404

from .models import Role, RoleSkill, RoleProject, RoleExperience, Certification
from .serializers import (
    RoleListSerializer, RoleDetailSerializer, RoleFullProfileSerializer,
    RoleSkillSerializer, RoleProjectSerializer, RoleExperienceSerializer,
    CertificationSerializer, SkillForRoleSerializer, ProjectForRoleSerializer,
    ExperienceForRoleSerializer
)


# ============================================================
# Public Role Views
# ============================================================

class RoleListView(generics.ListAPIView):
    """
    List all active roles.
    Used for role switcher component in frontend.
    
    GET /api/roles/
    """
    serializer_class = RoleListSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        return Role.objects.filter(is_active=True)


class RoleDetailView(generics.RetrieveAPIView):
    """
    Get details of a single role.
    
    GET /api/roles/{slug}/
    """
    serializer_class = RoleDetailSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'
    
    def get_queryset(self):
        return Role.objects.filter(is_active=True)


class RoleFullProfileView(generics.RetrieveAPIView):
    """
    Get complete profile for a role including all associated content.
    Single API call for the entire role-filtered portfolio.
    
    GET /api/roles/{slug}/full-profile/
    """
    serializer_class = RoleFullProfileSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'
    
    def get_queryset(self):
        return Role.objects.filter(is_active=True).prefetch_related(
            'role_skills__skill__category',
            'role_projects__project',
            'role_experiences__experience',
            'certifications'
        )


class DefaultRoleView(APIView):
    """
    Get the default role (or first active role if no default).
    
    GET /api/roles/default/
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        role = Role.objects.filter(is_active=True, is_default=True).first()
        if not role:
            role = Role.objects.filter(is_active=True).first()
        
        if not role:
            return Response(
                {'error': 'No active roles found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = RoleFullProfileSerializer(role, context={'request': request})
        return Response(serializer.data)


# ============================================================
# Role-Filtered Content Views
# ============================================================

class RoleSkillsView(APIView):
    """
    Get skills for a specific role.
    
    GET /api/roles/{slug}/skills/
    Query params:
        - primary_only: bool - Only return primary skills
    """
    permission_classes = [AllowAny]
    
    def get(self, request, slug):
        role = get_object_or_404(Role, slug=slug, is_active=True)
        
        role_skills = role.role_skills.filter(is_visible=True).select_related(
            'skill', 'skill__category'
        )
        
        # Filter for primary skills only if requested
        primary_only = request.query_params.get('primary_only', '').lower() == 'true'
        if primary_only:
            role_skills = role_skills.filter(is_primary=True)
        
        result = []
        for rs in role_skills:
            serializer = SkillForRoleSerializer(
                rs.skill,
                context={'role_skill': rs, 'request': request}
            )
            result.append(serializer.data)
        
        return Response(result)


class RoleProjectsView(APIView):
    """
    Get projects for a specific role.
    
    GET /api/roles/{slug}/projects/
    Query params:
        - featured_only: bool - Only return featured projects
    """
    permission_classes = [AllowAny]
    
    def get(self, request, slug):
        role = get_object_or_404(Role, slug=slug, is_active=True)
        
        role_projects = role.role_projects.filter(is_visible=True).select_related('project')
        
        # Filter for featured only if requested
        featured_only = request.query_params.get('featured_only', '').lower() == 'true'
        if featured_only:
            role_projects = role_projects.filter(is_featured=True)
        
        result = []
        for rp in role_projects:
            serializer = ProjectForRoleSerializer(
                rp.project,
                context={'role_project': rp, 'request': request}
            )
            result.append(serializer.data)
        
        return Response(result)


class RoleExperiencesView(APIView):
    """
    Get experiences for a specific role.
    
    GET /api/roles/{slug}/experience/
    """
    permission_classes = [AllowAny]
    
    def get(self, request, slug):
        role = get_object_or_404(Role, slug=slug, is_active=True)
        
        role_experiences = role.role_experiences.filter(is_visible=True).select_related('experience')
        
        result = []
        for re in role_experiences:
            serializer = ExperienceForRoleSerializer(
                re.experience,
                context={'role_experience': re, 'request': request}
            )
            result.append(serializer.data)
        
        return Response(result)


class RoleCertificationsView(generics.ListAPIView):
    """
    Get certifications for a specific role.
    
    GET /api/roles/{slug}/certifications/
    """
    serializer_class = CertificationSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        slug = self.kwargs.get('slug')
        role = get_object_or_404(Role, slug=slug, is_active=True)
        return role.certifications.filter(is_visible=True)


# ============================================================
# Admin/Management Views (Protected)
# ============================================================

class ToggleVisibilityView(APIView):
    """
    Toggle visibility of items for a role.
    
    POST /api/roles/visibility/
    Body: {
        "entity_type": "skill|project|experience",
        "role_id": 1,
        "entity_id": 1,
        "is_visible": true,
        "is_featured": false  # Optional, for projects only
    }
    """
    permission_classes = [IsAdminUser]
    
    def post(self, request):
        entity_type = request.data.get('entity_type')
        role_id = request.data.get('role_id')
        entity_id = request.data.get('entity_id')
        is_visible = request.data.get('is_visible')
        is_featured = request.data.get('is_featured')
        
        if entity_type not in ['skill', 'project', 'experience']:
            return Response(
                {'error': 'Invalid entity_type. Must be skill, project, or experience'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            if entity_type == 'skill':
                obj = RoleSkill.objects.get(role_id=role_id, skill_id=entity_id)
                if is_visible is not None:
                    obj.is_visible = is_visible
                obj.save()
                serializer = RoleSkillSerializer(obj)
            
            elif entity_type == 'project':
                obj = RoleProject.objects.get(role_id=role_id, project_id=entity_id)
                if is_visible is not None:
                    obj.is_visible = is_visible
                if is_featured is not None:
                    obj.is_featured = is_featured
                obj.save()
                serializer = RoleProjectSerializer(obj)
            
            else:  # experience
                obj = RoleExperience.objects.get(role_id=role_id, experience_id=entity_id)
                if is_visible is not None:
                    obj.is_visible = is_visible
                obj.save()
                serializer = RoleExperienceSerializer(obj)
            
            return Response(serializer.data)
        
        except (RoleSkill.DoesNotExist, RoleProject.DoesNotExist, RoleExperience.DoesNotExist):
            return Response(
                {'error': 'Association not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class BulkAssociateView(APIView):
    """
    Bulk associate items with a role.
    
    POST /api/roles/{slug}/associate/
    Body: {
        "entity_type": "skill|project|experience",
        "entity_ids": [1, 2, 3]
    }
    """
    permission_classes = [IsAdminUser]
    
    def post(self, request, slug):
        role = get_object_or_404(Role, slug=slug)
        entity_type = request.data.get('entity_type')
        entity_ids = request.data.get('entity_ids', [])
        
        if entity_type not in ['skill', 'project', 'experience']:
            return Response(
                {'error': 'Invalid entity_type'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        created = []
        
        if entity_type == 'skill':
            for eid in entity_ids:
                obj, was_created = RoleSkill.objects.get_or_create(
                    role=role, skill_id=eid
                )
                if was_created:
                    created.append(eid)
        
        elif entity_type == 'project':
            for eid in entity_ids:
                obj, was_created = RoleProject.objects.get_or_create(
                    role=role, project_id=eid
                )
                if was_created:
                    created.append(eid)
        
        else:  # experience
            for eid in entity_ids:
                obj, was_created = RoleExperience.objects.get_or_create(
                    role=role, experience_id=eid
                )
                if was_created:
                    created.append(eid)
        
        return Response({
            'message': f'Associated {len(created)} {entity_type}(s) with {role.name}',
            'created_ids': created
        })


# ============================================================
# Certification Views
# ============================================================

class CertificationListView(generics.ListAPIView):
    """
    List all certifications.
    
    GET /api/certifications/
    """
    serializer_class = CertificationSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        return Certification.objects.filter(is_visible=True)
