import pandas as pd
import numpy as np
import ast
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def convert(text):
    """
    Extract names from JSON-like lists.
    Example: genres, keywords
    """
    result = []

    for item in ast.literal_eval(text):
        result.append(item["name"])

    return result


def convert_cast(text):
    """
    Extract top 3 cast members.
    """
    result = []
    counter = 0

    for item in ast.literal_eval(text):
        if counter < 3:
            result.append(item["name"])
            counter += 1
        else:
            break

    return result


def fetch_director(text):
    """
    Extract director name from crew.
    """
    result = []

    for item in ast.literal_eval(text):
        if item["job"] == "Director":
            result.append(item["name"])
            break

    return result


def clean_data(items):
    """
    Remove spaces and convert to lowercase.
    """
    return [i.replace(" ", "").lower() for i in items]


def main():
    print("\nLoading datasets...")

    movies = pd.read_csv("data/tmdb_5000_movies.csv")
    credits = pd.read_csv("data/tmdb_5000_credits.csv")

    print("Datasets loaded successfully.")

    print("\nMerging datasets...")

    movies = movies.merge(credits, on="title")

    print("Merged shape:", movies.shape)

    # Select required columns
    movies = movies[
        [
            "movie_id",
            "title",
            "overview",
            "genres",
            "keywords",
            "cast",
            "crew",
        ]
    ]

    print("\nRemoving missing values...")

    movies.dropna(inplace=True)

    print("Remaining rows:", len(movies))

    print("\nProcessing features...")

    movies["genres"] = movies["genres"].apply(convert)
    movies["keywords"] = movies["keywords"].apply(convert)
    movies["cast"] = movies["cast"].apply(convert_cast)
    movies["crew"] = movies["crew"].apply(fetch_director)

    movies["overview"] = movies["overview"].apply(lambda x: x.split())

    movies["genres"] = movies["genres"].apply(clean_data)
    movies["keywords"] = movies["keywords"].apply(clean_data)
    movies["cast"] = movies["cast"].apply(clean_data)
    movies["crew"] = movies["crew"].apply(clean_data)

    print("Creating tags...")

    movies["tags"] = (
        movies["overview"]
        + movies["genres"]
        + movies["keywords"]
        + movies["cast"]
        + movies["crew"]
    )

    new_df = movies[["movie_id", "title", "tags"]]

    new_df["tags"] = new_df["tags"].apply(lambda x: " ".join(x))

    new_df["tags"] = new_df["tags"].str.lower()

    print("\nVectorizing movie tags...")

    cv = CountVectorizer(
        max_features=5000,
        stop_words="english"
    )

    vectors = cv.fit_transform(new_df["tags"]).toarray()

    print("Vector shape:", vectors.shape)

    print("\nCalculating cosine similarity...")

    similarity = cosine_similarity(vectors)

    print("Similarity matrix shape:", similarity.shape)

    print("\nSaving artifacts...")

    with open("engine/movies.pkl", "wb") as f:
        pickle.dump(new_df, f)

    with open("engine/similarity.pkl", "wb") as f:
        pickle.dump(similarity, f)

    print("\nArtifacts generated successfully!")

    print("\nSaved files:")
    print("engine/movies.pkl")
    print("engine/similarity.pkl")

    print("\nPhase 1 Part A completed successfully.")


if __name__ == "__main__":
    main()