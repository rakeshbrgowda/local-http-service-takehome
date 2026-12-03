# Local HTTP service

A small Python HTTP service packaged for Docker Compose. It uses only the Python standard library.

## Run it

Requirements: Docker with the Compose plugin.

```sh
docker compose up --build -d
```

Compose publishes the service on your laptop at `http://localhost:8080`. The container restarts after a process crash or Docker restart (`unless-stopped`); Docker also marks it healthy after `/health` responds successfully.

## Check it

```sh
curl -i http://localhost:8080/health
curl http://localhost:8080/hello
docker compose ps
```

`/health` returns HTTP 200 with `{"status":"ok", ...}`. `/hello` returns a JSON greeting. An unknown path returns HTTP 404.

Stop it with `docker compose down`.

## Tests

With Python 3.9 or newer installed, run:

```sh
python -m unittest -v
```

## One thing I would change next

For a real service, I would add structured request metrics and alert on a sustained increase in HTTP 5xx responses. That catches user-visible failures that a process-only health check can miss.
