# Lesson 05: Docker Images and Container Lifecycle

## 1. What is a Docker Image?

A Docker Image is a read-only template used to create Docker Containers.

It contains the application filesystem and configuration required to run an application.

Examples:

- nginx: Web Server
- python: Python Environment
- postgres: PostgreSQL Database
- redis: Redis Cache

## 2. Docker Image Commands

### Download an Image

```bash
docker pull nginx
```

Downloads the Nginx image from a Docker Registry.

### List All Images

```bash
docker images
```

Displays all locally available Docker Images.

### Remove an Image

```bash
docker rmi nginx
```

Removes a local image if it is not being used by an existing container.

## 3. What is a Docker Container?

A Docker Container is an isolated instance created from a Docker Image.

A single image can create multiple containers.

## 4. Create and Run a Container

```bash
docker run -d --name my-nginx nginx
```

Explanation:

- docker: Docker CLI.
- run: Creates and starts a new container.
- -d: Runs the container in detached mode.
- --name: Assigns a custom name.
- my-nginx: Container name.
- nginx: Image name.

## 5. Detached Mode

Detached mode runs a container in the background.

The terminal becomes available for other commands.

Example:

```bash
docker run -d --name my-nginx nginx
```

## 6. Container Management Commands

### Show Running Containers

```bash
docker ps
```

### Show All Containers

```bash
docker ps -a
```

### Stop a Container

```bash
docker stop my-nginx
```

### Start an Existing Container

```bash
docker start my-nginx
```

### Restart a Container

```bash
docker restart my-nginx
```

### Remove a Stopped Container

```bash
docker rm my-nginx
```

### Force Remove a Container

```bash
docker rm -f my-nginx
```

## 7. Difference Between docker run and docker start

| docker run | docker start |
|---|---|
| Creates a new container | Starts an existing container |
| Uses an image | Uses an existing container |
| Creates and starts | Starts only |

## 8. Difference Between docker ps and docker ps -a

| Command | Purpose |
|---|---|
| docker ps | Shows running containers |
| docker ps -a | Shows all containers |

## 9. Practical Workflow

```bash
# Download Nginx image
docker pull nginx

# List images
docker images

# Create and run container
docker run -d --name my-nginx nginx

# Check running containers
docker ps

# Stop container
docker stop my-nginx

# Check all containers
docker ps -a

# Start container
docker start my-nginx

# Stop and remove container
docker stop my-nginx
docker rm my-nginx
```

## 10. Important Concepts

- Images are reusable templates.
- Containers are instances created from images.
- One image can create multiple containers.
- Detached mode runs containers in the background.
- Stopped containers still exist until removed.
- Removing a container does not automatically remove its image.

## 11. What I Learned

- Docker Image management.
- Downloading images using docker pull.
- Running containers using docker run.
- Detached mode.
- Listing containers.
- Starting and stopping containers.
- Removing containers and images.