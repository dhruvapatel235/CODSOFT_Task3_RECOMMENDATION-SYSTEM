import json
import os

FILE_PATH = "favorites.json"


def load_favorites():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


def save_favorites(favorites):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(favorites, file, indent=4)


def add_favorite(movie):
    favorites = load_favorites()

    if movie not in favorites:
        favorites.append(movie)
        save_favorites(favorites)
        return True

    return False


def remove_favorite(movie):
    favorites = load_favorites()

    if movie in favorites:
        favorites.remove(movie)
        save_favorites(favorites)