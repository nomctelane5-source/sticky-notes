
# Sticky Notes Application

## Project Overview

The Sticky Notes Application is a Django-based web application
that allows users to create, view, update and delete personal notes.

## Features

- Create new sticky notes.
- View a list of existing notes.
- View individual note details.
- Update existing notes.
- Delete notes with confirmation.
- Store notes in an SQLite database.

## Technologies Used

- Python 3.14
- Django 6.1.3
- HTML and CSS
- SQLite

## Installation and Setup

Open a terminal in the project directory containing manage.py.

### 1. Create a virtual environment

    python -m venv .venv

### 2. Install project dependencies

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

### 3. Apply database migrations

    .\.venv\Scripts\python.exe manage.py migrate

### 4. Start the development server

    .\.venv\Scripts\python.exe manage.py runserver

### 5. Access the application

Open the following URL in a web browser:

http://127.0.0.1:8000/

## Running Unit Tests

Run the following command from the project directory:

    .\.venv\Scripts\python.exe manage.py test notes

## Design Documentation

The accompanying Django_UML folder contains:

- Use case diagram
- Class diagram
- Create note sequence diagram
- Read note sequence diagram
- Update note sequence diagram
- Delete note sequence diagram

## Submission Notes

The virtual environment, generated database and Python cache
files are excluded from the final submission.

The database can be recreated using the migration command.

## Author

Nomlinganiso Constance Telane

HyperionDev - AI Engineering Bootcamp
Level 2 - Task 12
