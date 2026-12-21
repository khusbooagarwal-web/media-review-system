
from database.database import get_connection
from factories.media_factory import MediaFactory


class MediaRepository:

    def create_media(self, media):
        query = """
            INSERT INTO media
                (title, media_type, genre, release_year)
            VALUES (%s, %s, %s, %s)
            RETURNING media_id, title, media_type, genre, release_year
        """

        with get_connection() as connection:
            row = connection.execute(
                query,
                (
                    media.title,
                    media.media_type,
                    media.genre,
                    media.release_year
                )
            ).fetchone()

        return MediaFactory.create_media(**row)

    def get_media_by_id(self, media_id: int):
        query = """
            SELECT media_id, title, media_type, genre, release_year
            FROM media
            WHERE media_id = %s
        """

        with get_connection() as connection:
            row = connection.execute(
                query, (media_id,)
            ).fetchone()

        if row is None:
            return None

        return MediaFactory.create_media(**row)

    def get_all_media(self):
        query = """
            SELECT media_id, title, media_type, genre, release_year
            FROM media
            ORDER BY media_id
        """

        with get_connection() as connection:
            rows = connection.execute(query).fetchall()

        return [
            MediaFactory.create_media(**row)
            for row in rows
        ]

    def search_media_by_title(self, title: str):
        query = """
            SELECT media_id, title, media_type, genre, release_year
            FROM media
            WHERE title ILIKE %s
            ORDER BY title
        """

        with get_connection() as connection:
            rows = connection.execute(
                query, (f"%{title}%",)
            ).fetchall()

        return [
            MediaFactory.create_media(**row)
            for row in rows
        ]
