class Movie:
    def _init_(self, movie_id, title, director, year, genre):
        self.movie_id = movie_id
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre

    def display(self):
        print(f"\nID: {self.movie_id}")
        print(f"Title: {self.title}")
        print(f"Director: {self.director}")
        print(f"Year: {self.year}")
        print(f"Genre: {self.genre}")


movies = []  # List to store movie objects


def find_movie(movie_id):
    for movie in movies:
        if movie.movie_id == movie_id:
            return movie
    return None


def add_movie():
    movie_id = input("Enter Movie ID: ").strip()
    if find_movie(movie_id):
        print("Movie ID already exists.")
        return

    title = input("Enter Title: ").strip()
    director = input("Enter Director: ").strip()

    year = input("Enter Release Year: ").strip()
    if not year.isdigit():
        print("Year must be a number.")
        return

    genre = input("Enter Genre: ").strip()

    movies.append(Movie(movie_id, title, director, int(year), genre))
    print("Movie added successfully!")


def view_movies():
    if not movies:
        print("No movies found.")
        return

    print("\nMovie List:")
    for movie in movies:
        movie.display()


def search_movie():
    title = input("Enter movie title to search: ").strip().lower()
    found = [movie for movie in movies if title in movie.title.lower()]

    if found:
        for movie in found:
            movie.display()
    else:
        print("Movie not found.")


def update_movie():
    movie_id = input("Enter Movie ID to update: ").strip()
    movie = find_movie(movie_id)
    if not movie:
        print("Movie not found.")
        return

    print("Leave blank to keep existing values.")
    new_title = input(f"New Title ({movie.title}): ").strip()
    new_director = input(f"New Director ({movie.director}): ").strip()
    new_year = input(f"New Year ({movie.year}): ").strip()
    new_genre = input(f"New Genre ({movie.genre}): ").strip()

    if new_year and not new_year.isdigit():
        print("Year must be a number.")
        return

    movie.title = new_title or movie.title
    movie.director = new_director or movie.director
    movie.year = int(new_year) if new_year else movie.year
    movie.genre = new_genre or movie.genre

    print("Movie updated successfully!")


def delete_movie():
    movie_id = input("Enter Movie ID to delete: ").strip()
    movie = find_movie(movie_id)

    if movie:
        movies.remove(movie)
        print("Movie deleted.")
    else:
        print("Movie not found.")


def menu():
    while True:
        print("\nMovie Manager Menu")
        print("1. Add Movie")
        print("2. View Movies")
        print("3. Search Movie")
        print("4. Update Movie")
        print("5. Delete Movie")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_movie()
        elif choice == '2':
            view_movies()
        elif choice == '3':
            search_movie()
        elif choice == '4':
            update_movie()
        elif choice == '5':
            delete_movie()
        elif choice == '6':
            print("Exiting Movie Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-6.")


# Start the program
menu()