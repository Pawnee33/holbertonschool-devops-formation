# Your first Dockerfile

It is a Node.js application using Express that displays the message “It doesn’t only work on my machine!” on PORT 3000.
The build is run from the 1-first_image/ folder.

## Build the image

```
docker build -t first-image .
```

## Run the container

```
docker run -d --name Developpeur -p 1994:3000 first-image
```

## Test

```
curl -w "\n" localhost:1994
```

Expected output:

```
It doesn't only work on my machine!
```
