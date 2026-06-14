import pickle
import difflib


class MovieRecommender:
    def __init__(self):
        print("Loading recommendation engine...")

        with open("engine/movies.pkl", "rb") as f:
            self.movies = pickle.load(f)

        with open("engine/similarity.pkl", "rb") as f:
            self.similarity = pickle.load(f)

        # Dictionary for case-insensitive lookup
        self.movie_lookup = {
            title.lower(): title
            for title in self.movies["title"].tolist()
        }

        print(f"Loaded {len(self.movies)} movies.")

    def recommend(self, movie_name, top_n=5):
        
        movie_name = movie_name.strip().lower()

        # Case-insensitive exact match
        if movie_name in self.movie_lookup:
            movie_name = self.movie_lookup[movie_name]

        else:
            suggestions = difflib.get_close_matches(
                movie_name,
                list(self.movie_lookup.keys()),
                n=5,
                cutoff=0.6
            )

            suggestions = [
                self.movie_lookup[s]
                for s in suggestions
            ]

            return {
                "success": False,
                "message": f"Movie '{movie_name}' not found.",
                "suggestions": suggestions
            }

        movie_index = self.movies[
            self.movies["title"] == movie_name
        ].index[0]

        distances = list(
            enumerate(self.similarity[movie_index])
        )

        distances = sorted(
            distances,
            key=lambda x: x[1],
            reverse=True
        )

        recommendations = []

        recommendations.append({
            "title": movie_name,
            "similarity": 100.00
        })

        for i in distances[1:top_n + 1]:
            recommendations.append({
                "title": self.movies.iloc[i[0]].title,
                "similarity": round(float(i[1]) * 100, 2)
            })

        return {
            "success": True,
            "movie": movie_name,
            "recommendations": recommendations
        }

    def get_all_movies(self):
        return sorted(
            self.movies["title"].tolist()
        )
    
    def autocomplete(self, query, limit=8):
        """
        Return movie suggestions while typing.
        """

        query = query.strip().lower()

        if not query:
            return []

        suggestions = []

        for title in self.movies["title"]:
            if query in title.lower():
                suggestions.append(title)

            if len(suggestions) >= limit:
                break

        return suggestions