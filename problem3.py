def move_genre_index(movies):
    genre_index = {}
    for title, genre_list in movies.items():
        for genre in genre_list:
            if genre not in genre_index:
                genre_index[genre] = [title]
            else:
                genre_index[genre].append(title)
    print(genre_index)

movies = {
    "Inception": ["Sci-Fi", "Action"],
    "The Matrix": ["Sci-Fi", "Action"],
    "Shrek": ["Animation", "Comedy"],
    "Toy Story": ["Animation", "Family"],
    "Interstellar": ["Sci-Fi", "Drama"]
}
move_genre_index(movies)