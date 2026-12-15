# Meet your first container

## Docker Commands :

```
docker run hello-world
docker run -d --name Holberton -p 8080:80 nginx
docker ps
curl localhost:8080
docker exec -it Holberton bash
ls /usr/share/nginx/html
cat /etc/os-release
exit
docker logs Holberton
docker stop Holberton
docker rm Holberton
docker ps -a
```

## Observations :

* `docker run -d --name Holberton -p 8080:80 nginx` : The first time, Docker downloaded the nginx image because it wasn’t on my machine. The second time, it didn’t download anything, it just created a new container with a new ID. This shows that an image is downloaded only once and can be used to create multiple containers.

* `docker exec -it Holberton bash` : Inside the container, `ls /usr/share/nginx/html` shows index.html, the page that curl returned to me, and `cat /etc/os-release` displays "Debian 13". This shows that the container has its own files and its own system, separate from my machine.

* `docker logs Holberton` : After running `curl localhost:8080`, the last line of the Docker logs showed my GET / request with a 200 status code. This shows that `-p 8080:80` maps port 8080 on my machine to port 80 in the container.
