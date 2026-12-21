# Lesson 03: Docker Architecture

## 1. What is Docker Architecture?

Docker follows a Client-Server architecture.

Different Docker components communicate with each other to build and run containers.

The main components are:

1. Docker Client
2. Docker Daemon
3. Docker Engine
4. Docker Registry
5. Docker Hub

## 2. Docker Client

Docker Client is the interface through which users communicate with Docker.

It provides Docker CLI (Command Line Interface).

Example:

```bash
docker run nginx
```

Here:
- docker = Docker CLI command
- run = Instruction to create and start a container
- nginx = Docker Image name

The Docker Client sends requests to the Docker Daemon through the Docker API.

## 3. Docker Daemon

Docker Daemon is a background service responsible for managing Docker objects.

Its executable is called:

```text
dockerd
```

Responsibilities:

- Managing Containers
- Managing Images
- Managing Networks
- Managing Volumes
- Building Images

The Docker Daemon receives requests and performs the required operations.

## 4. Docker Engine

Docker Engine is the core containerization technology.

Its client-server architecture includes:

1. Docker Daemon
2. Docker API
3. Docker CLI

### Docker API

The Docker API allows Docker Client and other compatible tools to communicate with the Docker Daemon.

The CLI uses this API to send instructions.

## 5. Docker Registry

A Docker Registry is a storage and distribution system for Docker Images.

It allows developers to upload and download Docker Images.

Examples:

- Docker Hub
- Amazon Elastic Container Registry (ECR)
- GitHub Container Registry (GHCR)

## 6. Docker Hub

Docker Hub is a popular public Docker Image Registry.

Developers can download existing images and publish their own images.

Examples of popular images:

| Image | Purpose |
|---|---|
| python | Python environment |
| nginx | Web server |
| postgres | PostgreSQL database |
| redis | Cache and data store |
| node | Node.js environment |

Website: https://hub.docker.com/

## 7. How Does Docker Run Command Work?

Consider this command:

```bash
docker run nginx
```

Execution flow:

Step 1:
Docker CLI receives the command.

Step 2:
Docker CLI sends a request through the Docker API.

Step 3:
Docker Daemon checks whether the nginx image exists locally.

Step 4:
If the image is unavailable, Docker pulls it from a configured registry.

Step 5:
Docker Daemon creates a container using that image.

Step 6:
Docker starts the container.

## 8. Docker Architecture Flow

```text
          USER
            |
            v
       Docker CLI
            |
            v
        Docker API
            |
            v
      Docker Daemon
        /       \
       /         \
   Images      Containers
      |
      |
 Docker Registry
      |
      v
   Docker Hub
```

Note:

Docker Hub is an external registry. The Docker Daemon communicates with registries when it needs to pull or push images.

## 9. Important Docker Commands

```bash
# Check Docker version
docker --version

# Download an image
docker pull nginx

# List available images
docker images

# List running containers
docker ps

# List all containers
docker ps -a

# Run a container
docker run nginx
```

We will understand these commands practically in upcoming lessons.

## 10. Summary

Docker Client sends instructions.

Docker Daemon manages Docker objects and performs operations.

Docker API enables communication.

Docker Registry stores and distributes Docker Images.

Docker Hub is a popular public Docker Registry.

Together, these components allow developers to build, distribute, and run containerized applications.

## What I Learned

- Docker Client
- Docker Daemon
- Docker Engine
- Docker API
- Docker Registry
- Docker Hub
- Internal workflow of docker run nginx