from factories.media_factory import MediaFactory

movie = MediaFactory.create_media(
    "movie", 1, "Inception", "Sci-Fi", 2010
)

web_show = MediaFactory.create_media(
    "web_show", 2, "Dark", "Thriller", 2017
)

song = MediaFactory.create_media(
    "song", 3, "Perfect", "Romance", 2017
)

print(type(movie).__name__)
print(type(web_show).__name__)
print(type(song).__name__)

print(movie.get_details())