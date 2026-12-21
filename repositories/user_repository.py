
from database.database import get_connection
from models.user import User


class UserRepository:

    def create_user(self, user: User):
        query = """
            INSERT INTO users (username, email, password_hash)
            VALUES (%s, %s, %s)
            RETURNING user_id, username, email, password_hash, created_at
        """

        with get_connection() as connection:
            row = connection.execute(
                query,
                (user.username, user.email, user.password_hash)
            ).fetchone()

        return User(**row)

    def get_user_by_id(self, user_id: int):
        query = """
            SELECT user_id, username, email, password_hash, created_at
            FROM users
            WHERE user_id = %s
        """

        with get_connection() as connection:
            row = connection.execute(
                query, (user_id,)
            ).fetchone()

        if row is None:
            return None

        return User(**row)

    def get_user_by_email(self, email: str):
        query = """
            SELECT user_id, username, email, password_hash, created_at
            FROM users
            WHERE email = %s
        """

        with get_connection() as connection:
            row = connection.execute(
                query, (email,)
            ).fetchone()

        if row is None:
            return None

        return User(**row)
