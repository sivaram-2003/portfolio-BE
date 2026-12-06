# Multi-Role Portfolio Architecture

## Overview

This architecture enables a single portfolio to showcase multiple professional roles/personas (Mobile Developer, Full Stack Developer, Cloud Engineer, etc.), where each role filters and customizes the displayed content.

## Database Schema

```
┌─────────────────┐       ┌─────────────────┐
│      ROLE       │       │     PROFILE     │
├─────────────────┤       ├─────────────────┤
│ id              │       │ id              │
│ slug (unique)   │◄──────│ active_role_id  │
│ name            │       │ full_name       │
│ title           │       │ email           │
│ tagline         │       │ bio             │
│ description     │       └─────────────────┘
│ theme_color     │
│ icon            │
│ is_active       │
│ is_default      │
│ experience_start│
└─────────────────┘
         │
         │ many-to-many (through tables)
         ▼
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│   ROLE_SKILL    │       │  ROLE_PROJECT   │       │ ROLE_EXPERIENCE │
├─────────────────┤       ├─────────────────┤       ├─────────────────┤
│ role_id         │       │ role_id         │       │ role_id         │
│ skill_id        │       │ project_id      │       │ experience_id   │
│ is_primary      │       │ is_featured     │       │ relevance_note  │
│ is_visible      │       │ is_visible      │       │ is_visible      │
│ display_order   │       │ display_order   │       │ display_order   │
│ proficiency_    │       │ contribution_   │       └─────────────────┘
│   override      │       │   note          │
└─────────────────┘       └─────────────────┘
```

## Files Created/Modified

### New Files (apps/roles/)

| File | Purpose |
|------|---------|
| `models.py` | Role, RoleSkill, RoleProject, RoleExperience, Certification models |
| `admin.py` | Admin interface with inline editors for associations |
| `serializers.py` | API serializers for roles and role-filtered content |
| `views.py` | API views including RoleFullProfileView for single-call data |
| `urls.py` | URL routing for role endpoints |
| `management/commands/seed_roles.py` | Command to create initial roles and associations |

### Modified Files

| File | Changes |
|------|---------|
| `portfolio_api/settings.py` | Added `apps.roles` to INSTALLED_APPS |
| `portfolio_api/urls.py` | Added `/api/roles/` route |
| `apps/profiles/models.py` | Added `active_role` ForeignKey |
| `apps/profiles/admin.py` | Added active_role field with autocomplete |
| `apps/profiles/serializers.py` | Added active_role_detail in response |
| `apps/projects/models.py` | Added `is_visible` field |
| `apps/projects/admin.py` | Added is_visible to list display/filters |
| `apps/projects/views.py` | Filter by is_visible |
| `apps/skills/models.py` | Added `is_visible` field |
| `apps/skills/admin.py` | Added is_visible to list display/filters |
| `apps/skills/serializers.py` | Filter skills by is_visible |
| `apps/experience/models.py` | Added `is_visible` field |
| `apps/experience/admin.py` | Added is_visible to list display/filters |
| `apps/experience/views.py` | Filter by is_visible |

## API Endpoints

### Public Endpoints

```
GET  /api/roles/                     # List all active roles
GET  /api/roles/default/             # Get default role with full profile
GET  /api/roles/{slug}/              # Get role details
GET  /api/roles/{slug}/full-profile/ # Complete role profile (single call)
GET  /api/roles/{slug}/skills/       # Skills for role
GET  /api/roles/{slug}/projects/     # Projects for role
GET  /api/roles/{slug}/experience/   # Experience for role
GET  /api/roles/{slug}/certifications/ # Certifications for role
```

### Admin Endpoints (Requires Authentication)

```
POST /api/roles/visibility/          # Toggle visibility of items
POST /api/roles/{slug}/associate/    # Bulk associate items with role
```

## Usage

### 1. Run Migrations

```bash
cd backend
py manage.py makemigrations roles
py manage.py makemigrations profiles projects skills experience
py manage.py migrate
```

### 2. Seed Base Data (if not done)

```bash
py manage.py seed_data
```

### 3. Seed Roles

```bash
py manage.py seed_roles
```

### 4. Test API

```bash
# List all roles
curl http://localhost:8000/api/roles/

# Get full profile for mobile developer
curl http://localhost:8000/api/roles/mobile-developer/full-profile/

# Get only featured projects for a role
curl http://localhost:8000/api/roles/mobile-developer/projects/?featured_only=true
```

## Admin Interface

Access the admin at `http://localhost:8000/admin/`

### Key Admin Features:

1. **Role Management** (`/admin/roles/role/`)
   - Create/edit roles with theme colors and icons
   - Inline editors for skills, projects, experience associations
   - View experience years and counts

2. **Bulk Association Management**
   - `/admin/roles/roleskill/` - Manage all role-skill associations
   - `/admin/roles/roleproject/` - Manage all role-project associations
   - `/admin/roles/roleexperience/` - Manage all role-experience associations

3. **Visibility Controls**
   - Global `is_visible` on projects, skills, experience (hides from all views)
   - Role-specific `is_visible` in association tables (hides for specific role only)

## Frontend Integration

### Role Switcher Component

```javascript
// Fetch all roles for the switcher
const roles = await fetch('/api/roles/').then(r => r.json());

// When user selects a role
const roleData = await fetch(`/api/roles/${roleSlug}/full-profile/`).then(r => r.json());

// roleData contains:
// - Role info (name, title, theme_color, etc.)
// - skills[] with role-specific ordering and proficiency
// - projects[] with role-specific featuring and contribution notes
// - experiences[] with role-specific relevance notes
// - certifications[]
```

### URL-Based Role Selection

```
/                     → Load default role
/mobile-developer     → Load mobile developer profile
/fullstack           → Load fullstack developer profile
```

## Design Patterns Used

1. **Strategy Pattern** - Role-based content filtering
2. **Repository Pattern** - Data access through serializers
3. **Decorator Pattern** - Visibility controls layered on top
4. **Factory Pattern** - Role-specific serializer context

## Seeded Roles

| Role | Slug | Theme Color |
|------|------|-------------|
| Mobile Developer | `mobile-developer` | Purple (#8B5CF6) |
| Full Stack Developer | `fullstack-developer` | Cyan (#06B6D4) |
| React Native Developer | `react-native-developer` | React Blue (#61DAFB) |
| Flutter Developer | `flutter-developer` | Flutter Blue (#02569B) |

## Next Steps

1. Run migrations
2. Seed roles
3. Update frontend to use role-based API
4. Add role switcher component
5. Implement URL-based role routing
