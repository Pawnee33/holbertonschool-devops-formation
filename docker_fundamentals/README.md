# Docker Fundamentals

Learning the basics of Docker: running containers, writing Dockerfiles, fixing broken images and interacting with running containers.

## Requirements

- Docker installed and running (`docker run hello-world` works)
- `curl` to test the apps

## Tasks

| Task | Directory / File | Description |
|------|------------------|-------------|
| 0. Meet your first container | `0-first_container.md` | Run an official nginx image, publish a port, curl it, open a shell, read the logs, stop and remove it. |
| 1. Your first Dockerfile | `1-first_image/` | A small Node/Express app with its Dockerfile. See its README for the build and run commands. |
| 2. Fix it: the Flask that won't start | `2-fix_flask/` | A broken Flask Dockerfile, fixed so the app builds and runs. |
| 3. Fix it: the missing module | `3-fix_express/` | A broken Express Dockerfile (missing dependencies, wrong port), fixed. |
| 4. Talk to your container | `4-interact.md` | Make the Task 1 message configurable with an environment variable, then use `exec`, `inspect` and `logs`. |

## Key commands

```
docker build -t IMAGE .
docker run -d --name NAME -p HOST_PORT:CONTAINER_PORT IMAGE
docker ps -a
docker logs NAME
docker exec -it NAME sh
docker stop NAME && docker rm NAME
```

## Author

Pawnee - [GitHub](https://github.com/Pawnee33)
