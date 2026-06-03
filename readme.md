# Leave Management System

A full-stack web application designed to streamline employee registration and leave request workflows. Built with a high-performance **FastAPI** backend, **SQLAlchemy** for database interactions, and a responsive frontend using plain HTML, CSS, and JavaScript. 

## 🚀 Project Overview

The objective of this project is to provide a unified platform where employees can apply for leave, managers/admins can review and process these requests, and overall leave statistics can be monitored. The system enforces clean architecture with separate modules for database connection, ORM modeling, Pydantic validation, and CRUD operations.

## 🏛️ System Architecture & Data Flow

The following diagram illustrates the functional architecture, showing how the frontend templates communicate with the FastAPI backend and the MySQL database.

```mermaid
graph TD
    %% Define Styles
    classDef frontend fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0f172a;
    classDef backend fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#0f172a;
    classDef database fill:#fef08a,stroke:#ca8a04,stroke-width:2px,color:#0f172a;

    %% Client Layer
    subgraph Client [User Interface Layer]
        UI[Jinja2 HTML Templates<br>Registration, Dashboard, Admin]:::frontend
        JS[script.js<br>Vanilla JS fetch API]:::frontend
        UI <-->|User Inputs & Views| JS
    end

    %% API Layer
    subgraph API [FastAPI Backend Layer]
        Main[main.py<br>API Routes & Static Serving]:::backend
        Schemas[schemas.py<br>Pydantic Data Validation]:::backend
        CRUD[crud.py<br>Business Logic & Queries]:::backend
        Models[models.py<br>SQLAlchemy Tables]:::backend
        DBConn[database.py<br>MySQL Engine & Session]:::backend

        JS <-->|HTTP GET, POST, PUT, DELETE| Main
        Main -->|Validates Payloads| Schemas
        Main -->|Routes Request| CRUD
        CRUD -->|Maps to Table| Models
        CRUD -->|Executes via Session| DBConn
    end

    %% Database Layer
    subgraph Storage [Database Layer]
        MySQL[(MySQL Database<br>employee_db)]:::database
    end

    %% Connections
    DBConn <-->|SQL Queries & Results| MySQL