from services.user_service import UserService
user_service=UserService()
try:
    user=user_service.create_user(
        username="Alice",
        email="alice@example.com"
    )
    print("User created successfully")
    print(user)
except ValueError as error:
    print("Error:",error)
user=user_service.get_user_by_email("alice@example.com")
if user:
    print("\nRetrieved User:")
    print("ID:", user.user_id)
    print("Username:", user.username)
    print("Email:", user.email)

if user:
    user_by_id = user_service.get_user(user.user_id)
    print("\nRetrieved by ID:", user_by_id)