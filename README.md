# 📝 Flask Notes App

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Online-brightgreen)](https://vibhuti77.pythonanywhere.com)

A Flask-based web application that allows users to securely create, read, update, and delete personal notes.  
The application uses session-based authentication, follows a modular Blueprint architecture, and is Dockerized for easy setup and deployment.

---

## 🚀 Features

- User authentication (Signup & Login)
- Session-based authentication
- Create, read, update, and delete (CRUD) notes
- User-specific data isolation
- Modular Flask application using Blueprints
- Unit tests for core functionality
- Dockerized setup for consistent environments

---

## 🛠 Tech Stack

- **Backend:** Python, Flask  
- **Database:** SQLite  
- **Authentication:** Session-based authentication  
- **Testing:** Pytest  
- **Containerization:** Docker  
- **Tools:** Git  

---

## 🧩 Project Structure

```
flask-notes-app-docker/
├── instance/
│ └── config.py # Instance-specific configuration
├── website/
│ ├── init.py # App factory & blueprint registration
│ ├── auth.py # Authentication routes
│ ├── views.py # Notes CRUD routes
│ ├── models.py # Database models
│ ├── static/ # Static assets
│ └── templates/ # HTML templates
├── tests/ # Unit tests
├── Dockerfile # Docker configuration
├── docker-compose.yml # Docker Compose setup
├── requirements.txt # Python dependencies
├── main.py # Application entry point
└── README.md
```


---

## 📌 Purpose of the Project

This project was built to strengthen understanding of Flask fundamentals, including:

- Session-based authentication and authorization
- CRUD operations with relational databases
- Modular application design using Blueprints
- Writing unit tests with Pytest
- Dockerizing Flask applications for deployment consistency

It serves as a clean reference for building production-ready Flask applications.

---

## ▶️ Running the Project Locally (Docker)

```bash
docker build -t flask-notes-app .
docker run -p 5000:5000 flask-notes-app
```

Open your browser and visit: http://localhost:5000

---

## ▶️ Running the Project Locally (Without Docker)

```bash
git clone https://github.com/your-username/flask-notes-app-docker.git
cd flask-notes-app-docker

python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # Linux / macOS

pip install -r requirements.txt
python main.py
```
Open: http://127.0.0.1:5000

