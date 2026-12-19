
# Python Project Management CLI Tool

## Project Overview

The Python Project Management CLI Tool is a command-line application that allows administrators to manage users, projects, and tasks.

The application is developed using Python and Object-Oriented Programming (OOP). It uses JSON for data persistence and Rich to display information in formatted terminal tables.

## Features

- Add and update users.
- Create and update projects.
- Add, update, and complete tasks.
- Assign projects to users.
- Assign tasks to users and projects.
- View all registered users, projects, and tasks.
- Validate user input using properties and setters.
- Store application data in a JSON database.
- Display information using Rich tables.
- Handle invalid input and missing records.
- Support automated testing using pytest.

## Technologies Used

- Python 3.12
- Object-Oriented Programming (OOP)
- argparse
- JSON
- Rich
- pytest
- Pipenv

## Project Structure

```text
python-project-management-cli/
│
├── data/
│   └── database.json
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── tests/
│   ├── __init__.py
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   ├── test_file_handler.py
│   └── test_main.py
│
├── utils/
│   ├── __init__.py
│   └── file_handler.py
│
├── main.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Bobo635-hub/python-project-management-cli.git
```

### 2. Navigate into the project directory

```bash
cd python-project-management-cli
```

### 3. Install Pipenv

```bash
pip install pipenv
```

### 4. Install project dependencies

```bash
pipenv install --dev
```

### 5. Run the application

```bash
pipenv run python main.py --help
```

## Available CLI Commands

### Add a User

```bash
pipenv run python main.py add-user --name "Rachel" --email "rachel@example.com"
```

### Update a User

```bash
pipenv run python main.py update-user --id 1 --name "Rachel Wanjohi"
```

### Add a Project

```bash
pipenv run python main.py add-project --user "Rachel" --title "Portfolio Website" --description "Build a personal portfolio website" --due-date "2027-02-15"
```

### Update a Project

```bash
pipenv run python main.py update-project --id 1 --title "Project Management CLI"
```

You can also update the description or due date using `--description` and `--due-date`.

### Add a Task

```bash
pipenv run python main.py add-task --project "Portfolio Website" --title "Design homepage" --assigned-to "Rachel"
```

### Update a Task

```bash
pipenv run python main.py update-task --task-id 1 --status "in progress"
```

Available task statuses:

- `pending`
- `in progress`
- `completed`

You can also update a task title using `--title`.

### List Users

```bash
pipenv run python main.py list-users
```

### List Projects

```bash
pipenv run python main.py list-projects
```

### List Tasks

```bash
pipenv run python main.py list-tasks
```

### Complete a Task

```bash
pipenv run python main.py complete-task --task-id 1
```

## Data Persistence

The application stores users, projects, and tasks in `data/database.json`.

JSON serialization converts application objects into dictionaries before saving them. Deserialization rebuilds the objects and reconnects their relationships when the application starts.

## Running Tests

Run the complete test suite using:

```bash
pipenv run pytest -v
```

The project currently has **29 passing tests** covering:

- User, project, and task models.
- Object relationships and validation.
- JSON file handling and persistence.
- CLI commands and update functionality.
- Invalid input handling.

## Object-Oriented Programming Concepts

The application demonstrates:

- **Inheritance:** The User class inherits from Person.
- **Encapsulation:** Properties and setters validate object attributes.
- **Relationships:** Users can own multiple projects, and projects can contain multiple tasks.
- **Class methods:** Used to create objects from dictionaries and retrieve registered objects.
- **Serialization:** Objects are converted into dictionaries for JSON storage.
- **Polymorphism:** The application uses inherited and overridden object representations.

## Known Limitations

- The application provides command-line management rather than a graphical interface.
- Users and projects are identified by their names in some CLI commands, so duplicate names may cause ambiguity.
- Project due dates are stored as strings in YYYY-MM-DD format.
- The application does not currently support deleting users, projects, or tasks.

## Author

Developed as a Python Object-Oriented Programming and CLI project.
