from database.database import get_connection


def test_connection():
    try:
        with get_connection() as connection:

            result = connection.execute(
                "SELECT current_database(), version()"
            ).fetchone()

            print("Database connected successfully!")
            print("Database:", result["current_database"])
            print("PostgreSQL version:", result["version"])

    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)


if __name__ == "__main__":
    test_connection()


