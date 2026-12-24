# Docker Commands — Part 2

## 1. File Management

```bash
docker cp test.txt my-container:/app/
docker cp my-container:/app/test.txt .
```
Copies files between host and container.

## 2. Monitoring

```bash
docker stats
docker stats my-container
```
Shows CPU, memory and network usage.

```bash
docker top my-container
```
Shows running processes.

```bash
docker port my-container
```
Shows published port mappings.

## 3. Container Management

```bash
docker rename old-name new-name
```
Renames a container.

```bash
docker pause my-container
docker unpause my-container
```
Pauses and resumes container processes.

## 4. Resource Limits

```bash
docker update --memory 512m my-container
docker update --cpus 1.5 my-container
```
Updates memory and CPU limits.

## 5. Disk Management

```bash
docker system df
docker system df -v
```
Shows Docker disk usage.

```bash
docker system prune
```
Removes unused Docker resources after confirmation.

```bash
docker system prune -a
```
Also removes unused images. Use carefully.

## Important Notes

- `docker cp`: Copy files.
- `docker stats`: Monitor resources.
- `docker top`: View processes.
- `docker port`: Check port mapping.
- `docker rename`: Rename container.
- `docker pause/unpause`: Suspend/resume processes.
- `docker update`: Change resource limits.
- `docker system df`: Check disk usage.
- `docker system prune`: Clean unused resources.