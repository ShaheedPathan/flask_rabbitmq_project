
# Flask + RabbitMQ + Celery Backend Assignment




## Project overview

### This project is a backend system built using:

- Flask 
- RabbitMQ 
- Celery 
- SQLite 
- SQLAlchemy

### The system demonstrates:

- REST API development
- Asynchronous task processing 
- Producer-consumer architecture
- RabbitMQ queue integration
- Celery worker processing
- Database operations using ORM
- Concurrent API requests using threading
## Features

1. POST API (Producer) 

Endpoint

```bash
POST /add_item
```

Request Body

```bash
{
  "item": "book"
}
```

Functionality

- Accepts JSON payload
- Inserts item into database with status = pending
- Sends message to RabbitMQ queue
- Returns HTTP 202 Accepted

2. Celery Worker (Consumer)

Functionality
- Consumes messages from RabbitMQ queue
- Processes item asynchronously
- Updates item status from pending to completed

3. Concurrent Threading API
Endpoint

```bash
GET /test?delay_value=5
```

Functionality
- Sends 5 concurrent GET requests to:

```bash
https://httpbin.org/delay/{delay_value}
```

- Uses Python threading
- Measures total execution time
- Returns total time taken

```bash
{
  "time_taken": 5.12
}
```

## Project Structure

```bash
flask_rabbitmq_project/
│
├── app.py
├── worker.py
├── producer.py
├── models.py
├── database.py
├── config.py
├── requirements.txt
├── items.db
└── README.md
```
## Database Schema

| Database Schema |                          |
|-----------------|--------------------------|
| Table: items    |                          |
| Column          | Type                     |
| id              | Integer (Auto Increment) |
| item            | Varchar(20)              |
| status          | Varchar(20)              |


## Technologies used

| Technology | Purpose                    |
| ---------- | -------------------------- |
| Python     | Programming Language       |
| Flask      | Backend API Framework      |
| RabbitMQ   | Message Queue              |
| Celery     | Background Task Processing |
| SQLite     | Database                   |
| SQLAlchemy | ORM                        |
| Threading  | Concurrency                |


## Installation and Setup 

### Step 1 — Clone Repository
```bash
git clone <your-github-repo-url>
```

### Step 2 — Navigate to Project Folder
```bash
cd flask_rabbitmq_project
```

### Step 3 — Create Virtual Environment
```bash
python -m venv venv
```

### Step 4 — Activate Virtual Environment

Windows
```bash
venv\Scripts\activate
```

### Step 5 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 6 — Install Erlang

Install compatible Erlang version for RabbitMQ.

Recommended:

- Erlang OTP 27

### Step 7 — Install RabbitMQ

Install RabbitMQ compatible with Erlang 27.

Recommended:

- RabbitMQ 3.13.7

### Step 8 — Start RabbitMQ Server

#### Open Command Prompt as Administrator


Navigate to RabbitMQ sbin folder:
```bash
cd "C:\Program Files\RabbitMQ Server\rabbitmq_server-4.0.9\sbin"
```


### Start RabbitMQ:
```bash
rabbitmq-server.bat
```
### Step 9 — Start Celery Worker

Open new terminal inside project folder:

```bash
celery -A worker worker --pool=solo --loglevel=info
```

### Step 10 — Start Flask Application

Open another terminal:
```bash
python app.py
```

## API Testing

1. POST API

URL
```bash
http://127.0.0.1:5000/add_item
```

Method
```bash
POST
```

Request Body
```bash
{
  "item": "book"
}
```

Expected Response
```bash
{
  "message": "Item added successfully"
}
```

Expected Status Code
```bash
202 Accepted
```

2. GET Threading API
URL
```bash
http://127.0.0.1:5000/test?delay_value=5
```

Method
```bash
GET
```

Example Response
```bash
{
  "time_taken": 5.13
}
```

## Async Flow Architecture
```mermaid

Async Flow Architecture
Client
   |
   v
Flask API (Producer)
   |
   v
RabbitMQ Queue
   |
   v
Celery Worker (Consumer)
   |
   v
SQLite Database
```

## Important notes


- RabbitMQ server must be running before starting Celery worker.

- Celery worker must be running before testing POST API.

- SQLite database file is automatically created.

- Threading API demonstrates concurrency using Python threads.

## Generate Requirements.txt


If needed:
```bash
pip freeze > requirements.txt
```

## Authors

Developed as part of backend engineering assignment using Flask, RabbitMQ, Celery, SQLAlchemy, and threading.

