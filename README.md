# DevDeploy – Notes Application

## Project Overview

DevDeploy is a simple Python Flask-based Notes Web Application developed as part of the SkillMe DevOps Internship – Week 1 Task.

The application provides three REST API endpoints and is packaged using Docker so that it can run consistently across different environments.

## Technologies Used

- Python 3.12
- Flask
- Docker
- Git
- GitHub

## Project Structure

```text
devdeploy/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Application API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /notes | Returns a list of notes |
| GET | /health | Checks application health |

## Prerequisites

Install the following software:

- Python 3.12 or later
- Git
- Docker Desktop

## Run Application Locally

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd devdeploy
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start Application

```bash
python app.py
```

Open the following URLs:

- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

## Docker Instructions

### 1. Build Docker Image

```bash
docker build -t devdeploy .
```

### 2. Run Docker Container

```bash
docker run -d -p 8000:8000 --name devdeploy-container devdeploy
```

### 3. Check Running Containers

```bash
docker ps
```

### 4. View Container Logs

```bash
docker logs devdeploy-container
```

### 5. Stop Container

```bash
docker stop devdeploy-container
```

### 6. Remove Container

```bash
docker rm devdeploy-container
```

## Docker Image

Image Name: `devdeploy`

Container Port: `8000`

Host Port: `8000`

## Expected Results

- Home endpoint returns a welcome message.
- Notes endpoint returns a JSON list of notes.
- Health endpoint returns `{"status": "ok"}`.
- Docker container successfully runs the application.

## Learning Outcomes

Through this project, I learned:

- Basic Git workflow: init, add, commit and push.
- Creating a Python Flask web application.
- Creating and running a Docker image.
- Writing a Dockerfile using FROM, WORKDIR, COPY, RUN, EXPOSE and CMD.
- Running Docker containers with port mapping.
- Checking application logs using Docker.

## Author

Harsa Naik


