📌 PROJECT BRIEF (Client Instructions)
Project Name

Vehicle Service & Fuel Tracking System

🟢 LEVEL 1 — BEGINNER (Mandatory MVP)
Objective

Build a console-based application to manage vehicles and their service history.

Functional Requirements

The system shall allow adding a vehicle using:

Plate number (unique)

Brand

Model

Year

The system shall allow listing all vehicles.

The system shall allow adding a service record to a vehicle:

Service date

Service type

Cost

The system shall allow viewing service history of a vehicle.

Technical Requirements

Language: Python

Database: MySQL

Use mysql-connector-python

Use virtual environment

SQL tables must be created by the application (not manually)

Use basic functions

Use procedural style (no classes yet)

Constraints

No hardcoded data

No global database connections

No external frameworks

Deliverables

Python files

MySQL schema created by code

Console interaction

🟡 LEVEL 2 — INTERMEDIATE (Production Ready)
Objective

Refactor the system into a clean backend structure with proper design.

Functional Requirements

Convert vehicle and service logic into classes.

Add fuel consumption tracking per vehicle:

Date

Liters

Odometer value

Add the ability to:

Calculate total fuel consumed per vehicle

Calculate average consumption

Add a menu-driven interface (loop-based).

Technical Requirements

Apply OOP principles

Encapsulation

Separation of concerns

Use repository / data-access layer

Use exception handling

Use transactions

Use parameterized queries

Use environment variables for DB credentials

Constraints

No duplicated code

Database connections must be reusable

Errors must not crash the program

Deliverables

Clear folder structure

Class-based architecture

Reusable database module

🔴 LEVEL 3 — ADVANCED / EXPERT (Backend Engineer Level)
Objective

Transform the system into a professional-grade backend application.

Functional Requirements

Add user roles:

Admin

Operator

Implement authentication (username/password).

Add audit logs for:

Data creation

Updates

Deletions

Add soft deletes (no physical deletion).

Add reporting features:

Monthly fuel report

Highest fuel consumption vehicles

Service cost per vehicle

Technical Requirements

Use design patterns:

Factory

Repository

Use database migrations

Add unit tests (pytest)

Add logging

Add configuration files

Enforce data validation

Follow PEP8

Constraints

No business logic in UI layer

Full separation between:

Models

Services

Database

Test coverage required

Deliverables

Clean Git repository

README with setup instructions

Requirements file

Tests folder

Logs folder

🧠 WHAT THIS PROJECT TEACHES (implicitly)

Python fundamentals

MySQL integration

Backend architecture

OOP

Error handling

Database design

Testing

Clean code

Real-world backend thinking

Final Client Note

This project must be built incrementally.
Each level must be stable before moving to the next.
Code quality and structure are as important as functionality.
