# Lesson 06: Docker Run Command in Depth

## 1. What is docker run?

The docker run command creates and starts a new Docker container using a specified image.

Syntax:

```bash
docker run [OPTIONS] IMAGE
```

Example:

```bash
docker run nginx
```

## 2. Foreground Mode

By default, docker run can attach the terminal to the container's main process.

Example:

```bash
docker run nginx
```

Characteristics:

- Terminal remains attached.
- Container output appears in the terminal.
- Ctrl + C can stop the attached container.

## 3. Detached Mode

Detached mode runs a container in the background.

Command:

```bash
docker run -d --name my-nginx nginx
```

Here:

- -d: Detached mode.
- --name: Custom container name.
- nginx: Image name.

## 4. Port Mapping

Port mapping allows users to access services running inside containers through host machine ports.

Syntax:

```bash
-p HOST_PORT:CONTAINER_PORT
```

Example:

```bash
docker run -d -p 8080:80 --name my-nginx nginx
```

Explanation:

- 8080: Host machine port.
- 80: Container port.

Access Nginx using:

http://localhost:8080

## 5. Container Naming

Custom container names can be assigned using --name.

Example:

```bash
docker run -d --name backend nginx
```

The container name is backend.

## 6. Environment Variables

Environment variables provide configuration to applications.

The -e option is used to define environment variables.

Example:

```bash
docker run -d \
  --name my-app \
  -e APP_ENV=development \
  -e APP_VERSION=1.0 \
  nginx
```

Check environment variables:

```bash
docker exec my-app printenv
```

Important:

Sensitive values such as passwords and API keys should not be exposed in command history or public repositories.

## 7. Docker Logs

Display container logs:

```bash
docker logs my-nginx
```

Display the last 50 lines:

```bash
docker logs --tail 50 my-nginx
```

Follow logs continuously:

```bash
docker logs -f my-nginx
```

## 8. Docker Inspect

Docker inspect displays detailed information about Docker objects.

Example:

```bash
docker inspect my-nginx
```

Check container status:

```bash
docker inspect --format='{{.State.Status}}' my-nginx
```

## 9. Important Commands Summary

| Command | Purpose |
|---|---|
| docker run nginx | Run a container |
| docker run -d nginx | Run in background |
| docker run -p 8080:80 nginx | Map host and container ports |
| docker run --name app nginx | Assign a container name |
| docker run -e KEY=VALUE nginx | Set environment variable |
| docker logs app | View logs |
| docker logs -f app | Follow logs |
| docker inspect app | View detailed information |
| docker exec app printenv | View environment variables |

## 10. Practical Workflow

```bash
docker rm -f my-nginx

docker run -d \
  -p 8080:80 \
  --name my-nginx \
  -e APP_ENV=development \
  nginx

docker ps

docker logs my-nginx

docker exec my-nginx printenv

docker inspect my-nginx

docker stop my-nginx

docker rm my-nginx
```

## 11. What I Learned

- Foreground and Detached modes.
- Port mapping.
- Container naming.
- Environment variables.
- Container logs.
- Docker inspect.
- Running an Nginx web server inside Docker.