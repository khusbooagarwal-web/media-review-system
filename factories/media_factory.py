
from models.movie import Movie
from models.web_show import WebShow
from models.song import Song


class MediaFactory:

    @staticmethod
    def create_media(
        media_type,
        media_id,
        title,
        genre=None,
        release_year=None
    ):

        media_type = media_type.lower()

        if media_type == "movie":
            return Movie(
                media_id=media_id,
                title=title,
                media_type=media_type,
                genre=genre,
                release_year=release_year
            )

        elif media_type == "web_show":
            return WebShow(
                media_id=media_id,
                title=title,
                media_type=media_type,
                genre=genre,
                release_year=release_year
            )

        elif media_type == "song":
            return Song(
                media_id=media_id,
                title=title,
                media_type=media_type,
                genre=genre,
                release_year=release_year
            )

        else:
            raise ValueError(
                f"Unsupported media type: {media_type}"
            )
