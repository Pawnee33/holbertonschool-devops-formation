# Talk to your container

## 1. Pass an environment variable

```
docker build -t first-image .
docker run -d --name Developpeur -p 1994:3000 -e NAME=Pawnee first-image
curl -w "\n" localhost:1994
```
Output: `Hello Pawnee, it doesn't only work on my machine!`

Observation: the app reads `process.env.NAME`. With `-e NAME=Pawnee`, the same image shows a different message without changing the code or rebuilding. Without `-e`, it shows the default value: `Hello World`.

## 2. Read it from inside (exec)

```
docker exec Developpeur printenv NAME
```

Output: `Pawnee`

Observation: `exec` runs a command inside the running container. The variable really exists in the container's environment, not in the code.

## 3. Inspect the container

```
docker inspect Developpeur
docker logs Developpeur
```

Observation: in `Config.Env`, I can see `NAME=Pawnee`. `inspect` also shows the status (`running`), the port mapping (1994 vers 3000) and the command (`node server.js`). `docker logs` shows what the app prints: `Example app listening on port 3000`.
