---
name: spec-kit-workflow
description: "Create structured specifications using Spec-Kit Plus conventions. Generates feature specs, API specs, database schemas, and UI specs in organized markdown format. Use when planning features or documenting requirements."
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
---

# Spec-Kit Workflow Skill

## What This Does
Provides templates and conventions for creating specifications following Spec-Kit Plus patterns. Ensures consistent documentation across all project phases.

## When to Use This
- Planning a new feature
- Documenting API endpoints
- Defining database schemas
- Specifying UI components
- Creating acceptance criteria

## Templates

### Feature Specification Template
```markdown
# Feature Specification: [FEATURE NAME]

**Feature Branch**: `[###-feature-name]`
**Created**: [DATE]
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - [Brief Title] (Priority: P1)
[Description]

**Acceptance Scenarios**:
1. **Given** [state], **When** [action], **Then** [outcome]

### Edge Cases
- What happens when [boundary condition]?

## Requirements

### Functional Requirements
- **FR-001**: System MUST [capability]
- **FR-002**: Users MUST be able to [action]

### Key Entities
- **[Entity]**: [Description, key attributes]

## Success Criteria
- **SC-001**: [Measurable outcome]
```

### API Specification Template
```markdown
# API Specification: [API NAME]

## Base URL
- Development: http://localhost:8000
- Production: https://api.example.com

## Authentication
[Auth requirements]

## Endpoints

### GET /api/resource
**Description**: [What it does]
**Request**: [Parameters]
**Response**: [Schema]
**Errors**: [Error codes]
```

### Database Schema Template
```markdown
# Database Schema: [SCHEMA NAME]

## Tables

### table_name
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | integer | PRIMARY KEY | Unique ID |

## Indexes
- table.column (purpose)

## Relationships
- table1.fk -> table2.pk (type)
```

## Directory Structure
```
specs/
├── overview.md
├── architecture.md
├── features/
│   ├── task-crud.md
│   └── authentication.md
├── api/
│   ├── rest-endpoints.md
│   └── mcp-tools.md
├── database/
│   └── schema.md
└── ui/
    ├── components.md
    └── pages.md
```

## Quality Checklist
- [ ] User stories have Given-When-Then format
- [ ] Requirements use RFC 2119 keywords (MUST/SHOULD/MAY)
- [ ] No implementation details in specs
- [ ] All entities described without code
- [ ] Success criteria are measurable
