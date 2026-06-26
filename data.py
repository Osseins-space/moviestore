import os
import json
from typing import Any
movies=[]
MOVIE="movies.json"

#FUNCTIONS TO LOAD MOVIES

def load_movies():
    if os.path.exists(MOVIE):
        with open(MOVIE,"r") as file:
            return json.load(file)
    return[]
    
movies=load_movies()
    
# FUNCTION TO SAVE MOVIES

def save_movies(movies):
    with open(MOVIE, "w") as file:
        json.dump(movies,file,indent=4)
        
# Function to add movies
def add_movies(
    title: Any,
    genre: Any,
    price: Any,
    quantity: Any
) -> None:
    movie = {
        "id": len(movies) + 1,
        "title": title,
        "genre": genre,
        "price": price,
        "quantity": quantity
    }
    movies.append(movie)
    save_movies(movies)
    print(f"{title} added successfully")
    
# DISPLAY MOVIES

def display_movies():
    if not movies:
        print("No movies available")
        return
    print("All Movies")
    for movie in movies:
        print(f"id: {movie['id']}")
        print(f"title: {movie['title']}")
        print(f"genre: {movie['genre']}")
        print(f"price: {movie['price']}")
        print(f"quantity: {movie['quantity']}")
        
# UPDATE MOVIES

def update_movies(title, new_title, new_genre, new_price, new_quantity):
    for movie in movies:
        if movie['title'].lower() == title.lower():
            print("Movie found!!!")

            if new_title:
                movie['title'] = new_title
            if new_genre:
                movie['genre'] = new_genre
            if new_price:
                movie['price'] = new_price
            if new_quantity:
                movie['quantity'] = new_quantity

            save_movies(movies)
            print("Movie updated successfully")
            return

    print(f"Movie {title} not found")
    
# SEARCH MOVIES
def search_movies(title):
    for movie in movies:
        if movie['title'].lower() == title.lower():
            print(
                f"Movie: {movie['title']}\n"
                f"Genre: {movie['genre']}\n"
                f"Price: ${movie['price']}\n"
                f"Quantity: {movie['quantity']}"
            )
            return

    print(f"{title} was not found in the database")
    
    
# FUNCTION TO SEARCH MOVIES BY GENRE
def search_by_genre(genre):
    found=False
    
    for movie in movies:
        if movie['genre'].lower() == genre.lower():
            print(movie['title'])
            found=True

    if not found:
        print(f"No movies found in the genre: {genre}")


#DELETING MOVIES

def delete_movies(title):
    for movie in movies:
        if movie['title'].lower() == title.lower():
            movies.remove(movie)
            save_movies(movies)
            print(f"{title} deleted successfully")
            return

    print(f"Movie {title} not found")
    
