
from database.database import get_connection
from models.review import Review


class ReviewRepository:

    def create_review(self, review: Review):
        query = """
            INSERT INTO reviews
                (user_id, media_id, rating, comment)
            VALUES (%s, %s, %s, %s)
            RETURNING review_id, user_id, media_id,
                      rating, comment, created_at
        """

        with get_connection() as connection:
            row = connection.execute(
                query,
                (
                    review.user_id,
                    review.media_id,
                    review.rating,
                    review.comment
                )
            ).fetchone()

        return Review(**row)

    def get_review_by_id(self, review_id: int):
        query = """
            SELECT review_id, user_id, media_id,
                   rating, comment, created_at
            FROM reviews
            WHERE review_id = %s
        """

        with get_connection() as connection:
            row = connection.execute(
                query, (review_id,)
            ).fetchone()

        if row is None:
            return None

        return Review(**row)

    def get_reviews_for_media(self, media_id: int):
        query = """
            SELECT review_id, user_id, media_id,
                   rating, comment, created_at
            FROM reviews
            WHERE media_id = %s
            ORDER BY created_at DESC
        """

        with get_connection() as connection:
            rows = connection.execute(
                query, (media_id,)
            ).fetchall()

        return [
            Review(**row)
            for row in rows
        ]
