\# Online Code Judge



A web-based Online Code Judge built with Django, Docker, PostgreSQL, Redis, and Celery. It allows users to submit programming solutions and receive automated evaluation results.



\## Features



\- User authentication and role-based access.

\- Programming problem management.

\- Code submissions and submission history.

\- Automated code evaluation through a background worker.

\- Support for Python, C++, and Java.

\- Docker-based execution environment.

\- Test-case comparison and submission verdicts.

\- Submission status updates.



\## Technology Stack



| Component | Technology |

|---|---|

| Backend | Python, Django |

| Database | PostgreSQL |

| Background Tasks | Celery |

| Message Broker | Redis |

| Code Execution | Docker |

| Email Testing | Mailpit |

| Languages | Python, C++, Java |



\## Requirements



\- Docker Desktop

\- Docker Compose

\- Git



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/awais295/OnlineCodeJudge.git

cd OnlineCodeJudge

```



\### 2. Configure environment variables



Create a `.env` file using `.env.example` as a template.



On Windows CMD:



```cmd

copy .env.example .env

```



Update the environment values if required.



\### 3. Build and start the project



```bash

docker compose up --build -d

```



\### 4. Apply database migrations



```bash

docker compose exec web python manage.py migrate

```



\### 5. Check the Django configuration



```bash

docker compose exec web python manage.py check

```



\## Useful Commands



View running containers:



```bash

docker compose ps

```



View application logs:



```bash

docker compose logs -f web

```



View worker logs:



```bash

docker compose logs -f worker

```



Run automated tests:



```bash

docker compose exec web python manage.py test

```



Stop the application:



```bash

docker compose down

```



\## Supported Verdicts



The judge currently supports verdicts including:



\- Accepted

\- Wrong Answer

\- Compilation Error

\- Runtime Error

\- Time Limit Exceeded

\- Internal Error



\## Project Purpose



This project was developed as an academic assignment to demonstrate web development, database integration, asynchronous task processing, and automated code evaluation using Docker.



\## Repository



GitHub: https://github.com/awais295/OnlineCodeJudge

