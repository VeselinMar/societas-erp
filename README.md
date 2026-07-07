# Societas ERP

Custom ERP solution built on top of **Odoo 18** for managing members, organizations, and community participation.

The project demonstrates the design and implementation of a modular Odoo application with custom business models, relationships, and organizational workflows.

## Project Overview

Societas ERP is designed as a management system for an organization that needs to maintain structured information about:

* Members and their profiles
* Membership history
* Skills and interests
* Academic and professional background
* Organizational departments
* Leadership roles and board participation
* External organizations such as universities, employers, partners, and sponsors

The initial implementation focuses on the member management domain and serves as a foundation for additional ERP functionality.

## Technology Stack

* **ERP Framework:** Odoo 18
* **Programming Language:** Python
* **Database:** PostgreSQL
* **ORM:** Odoo ORM
* **Frontend:** Odoo Web Client
* **Development Environment:** PyCharm + Python Virtual Environment

## Repository Structure

```
societas-erp/
│
├── README.md
│
└── custom_addons/
    │
    └── societas_member/
        ├── __manifest__.py
        ├── models/
        ├── views/
        ├── static/
        └── README.md
```

The repository contains custom addons only. The Odoo framework itself is maintained separately.

## Current Module

### societas_member

The `societas_member` addon manages member-related information.

Implemented models:

### Member

Central entity representing a person associated with the organization.

Features:

* Personal profile linked to Odoo contacts
* Membership information
* Academic information
* Professional information
* Skills and interests
* Availability information
* Department participation
* Board positions
* Membership periods

### Membership Type

Defines different categories of membership:

* Student
* Regular
* Partner
* Honorary
* Supporting

### Membership Period

Tracks historical membership data:

* Membership type
* Start and end dates
* Annual fees
* Active periods

### Skills and Interests

Reusable classification models for:

* Member capabilities
* Areas of interest
* Matching members with activities and opportunities

### Departments

Organizational grouping of members into teams or functional areas.

### Board and Board Positions

Management of leadership structures:

* Boards
* Board membership
* Roles
* Appointment periods

## Data Model Concepts

The project demonstrates common Odoo ORM patterns:

* `Many2one` relationships
* `One2many` relationships
* `Many2many` relationships
* Computed fields
* Selection fields
* Integration with existing Odoo models (`res.partner`)
* Chatter support through `mail.thread`

## Development Notes

The project follows Odoo addon development conventions:

* Business logic is separated into models
* Odoo core is kept separate from custom development
* Custom modules are placed in a dedicated addons path
* Each addon contains its own documentation

## Future Development

Planned improvements:

* User interface views
* Menus and navigation
* Access rights and security rules
* Member search and filtering
* Organization/partner management
* Events and activities
* Communication workflows
* Reporting dashboards

## Running the Project

Example development command:

```bash
python odoo-bin -c odoo.conf
```

The custom addon path should include:

```
societas-erp/custom_addons
```

## Purpose

This project serves both as:

1. A practical ERP system foundation for organizational management.
2. A demonstration project showcasing Odoo development skills, Python ORM modelling, and ERP customization.
