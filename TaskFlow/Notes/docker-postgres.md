# Docker – PostgreSQL & Volumes

## PostgreSQL Container
- `postgres:17` – Official PostgreSQL image.
- `POSTGRES_USER` – Initial database user.
- `POSTGRES_PASSWORD` – Initial user password.
- `POSTGRES_DB` – Initial database name.
- Default PostgreSQL port: `5432`.

## Docker Volume
- Volume stores persistent data outside the container's writable layer.
- Container deletion does not automatically delete a named volume.
- Database data path: `/var/lib/postgresql/data`.

## Important Commands

```bash
docker pull postgres:17
docker volume create taskflow-db-data
docker volume ls
docker volume inspect taskflow-db-data
docker ps
docker logs taskflow-db
docker exec -it taskflow-db psql -U taskflow -d taskflow_db
docker rm -f taskflow-db
```

## Port Mapping

`-p HOST_PORT:CONTAINER_PORT`

Example: `-p 5432:5432`

## Volume Mapping

`-v VOLUME_NAME:CONTAINER_PATH`

Example: `-v taskflow-db-data:/var/lib/postgresql/data`

## Important Difference
- Container: Runs the PostgreSQL process.
- Image: Provides the PostgreSQL environment.
- Volume: Persists database files.

**Never delete a database volume unless its data is no longer needed or backed up.**