# Societas Members

## Overview

**Societas Members** is an Odoo 18 module developed for **Societas Bulgarica**, a Bulgarian community NGO based in Vienna, Austria.

The module provides a foundation for managing the organization's members, memberships, skills, interests, teams, and leadership structures.

The goal is to create a flexible internal platform that supports:

* Membership management
* Member profiles
* Membership history
* Board administration
* Department and team organization
* Skill and interest tracking
* Future integration with events, projects, inventory, and volunteering workflows

---

# Design Philosophy

The module follows a few key principles:

## Model people, not categories

A person remains the same entity throughout their relationship with the organization.

For example:

```
Member:
    Ivan Petrov

Membership history:
    Student member
    2022 - 2025

    Regular member
    2025 - Present
```

Instead of creating separate models for student members and regular members, membership changes are stored as historical records.

This preserves data integrity and allows reporting over time.

---

# Architecture

## Members

The central model is:

```
societas.member
```

A member represents an individual participating in Societas Bulgarica.

The member profile is linked to Odoo's standard contact model:

```
res.partner
        |
        |
societas.member
```

This allows reuse of Odoo's existing contact functionality for:

* names
* email addresses
* phone numbers
* addresses
* organizations

---

# Models

## Member

Model:

```
societas.member
```

Purpose:

Stores organization-specific information about a person.

Main relationships:

```
Member
 |
 +-- Membership Periods
 |
 +-- Board Positions
 |
 +-- Departments
 |
 +-- Skills
 |
 +-- Interests
 |
 +-- University
 |
 +-- Employer
```

Member information includes:

### Membership

* Active status
* Join date
* Exit date
* Membership history

### Academic information

* University
* Study field
* Education level

### Professional information

* Employer
* Job title

### Volunteer matching information

* Skills
* Interests
* Availability
* Travel capability

---

# Membership Type

Model:

```
societas.membership_type
```

Defines available membership categories.

Examples:

* Student
* Regular
* Partner
* Honorary
* Supporting

A membership type contains:

* Name
* Category code
* Annual fee
* Active status

Membership types are separated from members because the organization may change membership rules over time.

---

# Membership Period

Model:

```
societas.membership_period
```

Stores historical membership states.

Example:

```
Member:
Maria Ivanova

Membership periods:

Student
01.10.2023 - 30.09.2025

Regular
01.10.2025 - Present
```

This avoids overwriting historical information when a member changes category.

---

# Boards

## Board

Model:

```
societas.board
```

Represents formal leadership bodies.

Examples:

* Student Board
* Regular Board

---

## Board Position

Model:

```
societas.board.position
```

Stores leadership roles and their duration.

Examples:

```
Regular Board

Chair
Ivan Petrov
2025 - 2026
```

A separate model is used because board membership is historical and members may serve multiple roles over time.

---

# Departments

Model:

```
societas.department
```

Departments represent operational teams.

Examples:

* Events
* Education
* Sports
* IT
* Marketing
* Communications

Members and departments have a many-to-many relationship:

```
Member <----> Department
```

A member can participate in multiple teams.

Example:

```
Maria

Departments:
- Events
- Education
```

---

# Skills

Model:

```
societas.skill
```

Stores member capabilities.

Examples:

* Programming
* Accounting
* Graphic Design
* Public Speaking
* Project Management

Skills are used for future project and volunteer matching.

---

# Interests

Model:

```
societas.interest
```

Stores member interests.

Examples:

* Bulgarian culture
* Sports
* Education
* Artificial Intelligence
* Events

Interests are separated from skills because someone may be interested in an activity without having professional experience in it.

---

# Organizations

External organizations are managed using Odoo's standard model:

```
res.partner
```

Organizations may have different relationships with Societas.

Examples:

```
University of Vienna

- University of member
- Employer of member
- Event partner
- Sponsor
```

Using `res.partner` avoids duplicate records and allows organizations to participate in multiple business processes.

---

# Future Extensions

The module is designed as the foundation for additional Societas ERP functionality.

Planned extensions:

## Events

Possible features:

* Event management
* Attendance tracking
* Volunteer shifts
* Event resources

## Projects

Possible features:

* Project teams
* Tasks
* Stakeholders
* Member assignment based on skills and interests

## Inventory

Possible features:

* Equipment tracking
* Loans
* Storage locations
* Event materials

## Finance

Possible features:

* Membership payments
* Donations
* Sponsorship tracking

---

# Technical Information

## Framework

* Odoo 18
* Python
* PostgreSQL

## Module

```
societas_member
```

## License

LGPL-3

---

# Development Goals

This project serves two purposes:

1. Providing a practical internal ERP foundation for Societas Bulgarica.
2. Demonstrating Odoo development practices, including:

* Custom models
* Model relationships
* Use of standard Odoo models
* Business-oriented data modelling
* Extensible architecture
