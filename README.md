# flask-notes-app-docker

## Features

* User authentication (Signup & Login)
* Session-based authentication
* Create, read, update, and delete (CRUD) notes
* User-specific data isolation
* Modular Flask app using Blueprints
* Unit tests for core functionality
* Dockerized for consistent local setup

## Tech Stack

* Backend: Python, Flask
* Database: MySQL
* Authentication: Session-based auth
* Testing: Pytest
* Containerization: Docker
* Tools: Git

## Running the Application (Docker)

```
docker build -t flask-notes-app .
docker run -p 5000:5000 flask-notes-app
```
