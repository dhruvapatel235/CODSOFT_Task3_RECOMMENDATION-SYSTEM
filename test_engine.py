from engine.recommender import MovieRecommender


def main():
    recommender = MovieRecommender()

    print("\n=== CineMatch Recommendation Engine ===")

    while True:
        movie = input(
            "\nEnter movie name ('exit' to quit): "
        )

        if movie.lower() == "exit":
            print("Goodbye!")
            break

        result = recommender.recommend(movie)

        if result["success"]:
            print(
                f"\nBecause you liked '{result['movie']}',"
            )
            print("you may also enjoy:\n")

            for idx, rec in enumerate(
                    result["recommendations"], start=1):

                print(
                    f"{idx}. "
                    f"{rec['title']} "
                    f"({rec['similarity']}%)"
                )

        else:
            print("\nMovie not found.")

            if result["suggestions"]:
                print("\nDid you mean:")

                for suggestion in result["suggestions"]:
                    print(f"• {suggestion}")


if __name__ == "__main__":
    main()