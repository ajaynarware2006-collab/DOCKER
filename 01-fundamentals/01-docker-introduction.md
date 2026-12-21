# Lesson 01: Introduction to Docker

## 1. What is Docker?

Docker is an open-source platform used to build, package, ship, and run applications inside containers.

It allows developers to package an application along with its dependencies and configuration so that it can run consistently across different environments.

### Real-world Problem

Suppose we develop a Python FastAPI application.

Our application requires:
- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Other Python dependencies

The application works perfectly on our laptop, but when another developer tries to run it, errors may occur because of different Python versions, missing libraries, or configuration differences.

This problem is commonly known as:

"It works on my machine!"

Docker helps solve this problem by providing a consistent application environment.

## 2. Why Docker?

Docker is useful because:

1. Environment Consistency: Applications run consistently across environments.
2. Portability: Applications can be moved between compatible systems.
3. Isolation: Applications run in isolated containers.
4. Dependency Management: Required dependencies can be packaged.
5. Faster Deployment: Applications can be deployed more consistently.
6. Scalability: Multiple container instances can be created when needed.

## 3. Important Docker Terminology

### Docker Image
A Docker Image is a read-only template used to create containers.

Example:
Python 3.12 Docker Image.

### Docker Container
A container is an isolated running instance created from a Docker Image.

### Dockerfile
A Dockerfile is a text file containing instructions to build a Docker Image.

### Docker Hub
Docker Hub is a popular registry where Docker Images can be stored and downloaded.

### Docker Volume
A Docker Volume is used to persist data outside a container's writable filesystem.

## 4. Where is Docker Used?

- Backend Development
- Microservices Architecture
- Database Management
- AI and Machine Learning Deployment
- DevOps
- CI/CD Pipelines
- Cloud Deployment

## 5. Docker in Backend Development

Suppose we have a backend application:

FastAPI + PostgreSQL

We can run FastAPI and PostgreSQL in separate Docker containers.

This makes development and deployment easier to manage.

## 6. Important Docker Concepts

- One Docker Image can create multiple Containers.
- Containers are isolated environments.
- Containers generally share the host operating system kernel.
- Docker Images are reusable templates.
- Containers can be created, started, stopped, and removed.

## 7. Summary

Docker helps developers package and run applications in consistent, isolated, and portable environments.

It is an important technology for Backend Engineering, DevOps, Cloud Computing, and AI Engineering.

## What I Learned

- What Docker is.
- Why Docker is needed.
- What Images and Containers are.
- Where Docker is used.
- How Docker helps backend developers.