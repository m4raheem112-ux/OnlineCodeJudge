# Online Code Judge

A web-based Online Code Judge built with Django, Docker, PostgreSQL, Redis, and Celery. It allows users to submit programming solutions and receive automated evaluation results.

## Features

- User authentication and role-based access.
- Programming problem management.
- Code submissions and submission history.
- Automated code evaluation through a background worker.
- Support for Python, C++, and Java.
- Docker-based code execution environment.
- Test-case comparison and submission verdicts.
- Submission status updates.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Database | PostgreSQL |
| Background Tasks | Celery |
| Message Broker | Redis |
| Code Execution | Docker |
| Email Testing | Mailpit |
| Supported Languages | Python, C++, Java |

## Requirements

Before installing the project, make sure you have:

- Python
- Docker Desktop
- Docker Compose
- Git

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/m4raheem112-ux/OnlineCodeJudge.git
cd OnlineCodeJudge
```

### 2. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

On Windows CMD:

```cmd
copy .env.example .env
```

Update the environment variables if required.

### 3. Build and Start the Project

```bash
docker compose up --build -d
```

### 4. Apply Database Migrations

```bash
docker compose exec web python manage.py migrate
```

### 5. Check Django Configuration

```bash
docker compose exec web python manage.py check
```

## Useful Docker Commands

### View Running Containers

```bash
docker compose ps
```

### View Application Logs

```bash
docker compose logs -f web
```

### View Worker Logs

```bash
docker compose logs -f worker
```

### Run Automated Tests

```bash
docker compose exec web python manage.py test
```

### Stop the Project

```bash
docker compose down
```

## Supported Programming Languages

- Python
- C++
- Java

## Supported Verdicts

The judge currently supports the following submission verdicts:

- Accepted
- Wrong Answer
- Compilation Error
- Runtime Error
- Time Limit Exceeded
- Internal Error

## Project Architecture

The project uses the following components:

- **Django:** Handles the web application and backend logic.
- **PostgreSQL:** Stores users, problems, test cases, and submissions.
- **Redis:** Acts as the message broker.
- **Celery:** Processes code evaluation tasks asynchronously.
- **Docker:** Provides an isolated execution environment for submitted code.

## Project Purpose

This project was developed as an academic group assignment to demonstrate web development, database integration, asynchronous task processing, and automated code evaluation using Docker.

## Contributors

- **Raheem Alam** — [@m4raheem112-ux](https://github.com/m4raheem112-ux)
- **Awais Bin Yousaf** — [@awaisbinyousaf5566-maker](https://github.com/awaisbinyousaf5566-maker)

## Repository

[Online Code Judge — GitHub](https://github.com/m4raheem112-ux/OnlineCodeJudge)
