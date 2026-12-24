# Docker – TaskFlow Backend

## CMD
- CMD defines the default command executed when a container starts.
- Usually one CMD instruction is used per Dockerfile.
- The last CMD instruction takes effect.

### Exec Form
`CMD ["python", "main.py"]`

### Shell Form
`CMD python main.py`

## FastAPI CMD
`CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]`

- `uvicorn`: ASGI server.
- `app.main`: Python module path (`app/main.py`).
- `:app`: FastAPI application instance.
- `--host`: Network interface.
- `0.0.0.0`: Listen on all network interfaces.
- `--port`: Server port.
- `8000`: Port number.

## CMD vs RUN
- RUN executes during image build.
- CMD executes when the container starts.

## CMD vs ENTRYPOINT
- CMD provides default command/arguments.
- ENTRYPOINT defines the main executable.

## Important
Exec form is generally preferred for application containers.
