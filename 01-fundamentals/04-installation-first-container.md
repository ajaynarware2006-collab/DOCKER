# Lesson 04: Docker Installation and First Container

## 1. What is Docker Desktop?

Docker Desktop is an application that allows developers to build, manage, and run Docker containers on Windows and Mac.

It includes:

- Docker Engine
- Docker CLI
- Docker Compose
- Docker Build

## 2. What is WSL 2?

WSL stands for Windows Subsystem for Linux.

It allows users to run a Linux environment directly on Windows.

Docker Desktop uses WSL 2 to run Linux containers on Windows.

## 3. Docker Installation

To install Docker Desktop on Windows:

1. Check Windows compatibility.
2. Install or update WSL 2.
3. Download Docker Desktop.
4. Select the WSL 2 backend.
5. Complete installation.
6. Open Docker Desktop.

Official documentation:
https://docs.docker.com/desktop/setup/install/windows-install/

## 4. Verify Docker Installation

Check Docker CLI version:

```bash
docker --version
```

Check Docker Client and Server:

```bash
docker version
```

If both Client and Server information appear, Docker Engine is accessible.

## 5. Running the First Container

Command:

```bash
docker run hello-world
```

What happens internally?

1. Docker checks whether the image exists locally.
2. If unavailable, Docker downloads it from a registry.
3. Docker creates a container.
4. Docker starts the container.
5. The container prints a success message.
6. The container exits after completing its task.

## 6. Important Docker Commands

```bash
# Check Docker version
docker --version

# Show detailed Docker information
docker version

# List downloaded images
docker images

# Show running containers
docker ps

# Show all containers
docker ps -a

# Run the first container
docker run hello-world
```

## 7. Image vs Container

Image:
A read-only template used to create containers.

Container:
An isolated instance created from an image.

One image can be used to create multiple containers.

## 8. What I Learned

- Installed Docker Desktop.
- Understood WSL 2.
- Verified Docker installation.
- Ran my first Docker container.
- Learned basic Docker commands.

## 9. Practical Result

Successfully executed:

```bash
docker run hello-world
```

Expected result:

Hello from Docker!

This confirms that Docker is working correctly.