
from models.user import User
from models.review import Review
from factories.media_factory import MediaFactory

from repositories.user_repository import UserRepository
from repositories.media_repository import MediaRepository
from repositories.review_repository import ReviewRepository


# Initialize repositories
user_repo = UserRepository()
media_repo = MediaRepository()
review_repo = ReviewRepository()


# 1. Create a user
user = user_repo.get_user_by_email("alice@example.com")

if user is None:
    user = user_repo.create_user(
        User(
            user_id=None,
            username="Alice",
            email="alice@example.com"
        )
    )

print("USER:", user)


# 2. Create a movie
movie = MediaFactory.create_media(
    media_type="movie",
    media_id=None,
    title="Inception",
    genre="Sci-Fi",
    release_year=2010
)

movie = media_repo.create_media(movie)

print("\nCREATED MEDIA:", movie)


# 3. Create a review
review = Review(
    review_id=None,
    user_id=user.user_id,
    media_id=movie.media_id,
    rating=5,
    comment="Amazing movie!"
)

review = review_repo.create_review(review)

print("\nCREATED REVIEW:", review)


# 4. Retrieve media by ID
retrieved_movie = media_repo.get_media_by_id(
    movie.media_id
)

print("\nRETRIEVED MEDIA:")
print(retrieved_movie.get_details())


# 5. Retrieve reviews
reviews = review_repo.get_reviews_for_media(
    movie.media_id
)

print("\nREVIEWS:")
for item in reviews:
    print(item)


# 6. Search media
results = media_repo.search_media_by_title("inception")

print("\nSEARCH RESULTS:")
for item in results:
    print(item.title, item.media_type)
