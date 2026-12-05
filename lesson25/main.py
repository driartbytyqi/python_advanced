from typing import List

from fastapi import FastAPI, HTTPException
import models
import database
from models import Movie, MovieCreate

app = FastAPI()


@app.get("/")
def read_root():
    return {"Message": "Welcome to the movies CRUD API"}


@app.post("/movies/", response_model=Movie)
def create_movie(movie: MovieCreate):
    movie_id = database.create_movie(movie)
    return models.Movie(id=movie_id, **movie.dict())


@app.get("/movies/", response_model=List[Movie])
def read_movies():
    return database.read_movies()


@app.get("/movies/{movie_id}", response_model=Movie)
def read_movie(movie_id: int):
    movie = database.read_movie(movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: int, movie: MovieCreate):
    update = database.update_movie(movie_id, movie)
    if not update:
        raise HTTPException(status_code=404, detail="Movie not found")
    return database.read_movie(movie_id, **movie.dict())



@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    if not database.delete_movie(movie_id):
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"message": "Movie deleted"}
