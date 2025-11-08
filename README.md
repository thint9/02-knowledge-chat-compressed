# Movie Recommender System

This project provides a simple **Movie Recommender System** packaged in a Docker container.
You can build and run it easily using the commands below.

---

## How to Run the Application with Docker

### 1. Build the Docker image

```bash
docker build -t movie-recommender:v1 .
```

This command builds a Docker image named `movie-recommender` with the tag `v1`.

---

### 2. Run the container

```bash
docker run -p 3000:3000 --name movie-recommender-v1 movie-recommender:v1
```

---

### 3. Access the application

Once the container is running, open your browser and go to:

```
http://localhost:3000
```

You should now see the Movie Recommender System interface.

---

## Sample Data

A sample movie dataset is included in the repository at:

```
data/movies/sample_movies.csv
```

Upload this file through the application interface to test the **movie recommendation** feature.

You can also replace it with your own dataset in CSV format to try different movie lists.

---