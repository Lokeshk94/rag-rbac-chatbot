# auth.py - User authentication and role management

# Format: "username": {"password": "password", "role": "role-name"}
# Pattern: username = companyname_user, password = companyname@123

USERS = {
    "walmart_user": {
        "password": "walmart@123",
        "role": "walmart"
    },
    "tesla_user": {
        "password": "tesla@123",
        "role": "tesla"
    },
    "amazon_user": {
        "password": "amazon@123",
        "role": "amazon"
    },
    "google_user": {
        "password": "google@123",
        "role": "google"
    },
    "microsoft_user": {
        "password": "microsoft@123",
        "role": "microsoft"
    },
    "admin": {
        "password": "admin@123",
        "role": "admin"
    }
}


def login(username: str, password: str):
    """
    Check if username and password are correct.
    Returns the user's role if correct, None if wrong.
    """
    user = USERS.get(username)

    if user and user["password"] == password:
        return user["role"]

    return None


def get_allowed_namespace(role: str):
    """
    Each role can only access their own namespace in Pinecone.
    Admin can access all namespaces.
    """
    if role == "admin":
        return None  # admin gets no restriction

    return role  # e.g. "walmart", "tesla", "amazon"


def add_user(username: str, password: str, role: str):
    """
    Dynamically add a new user.
    In a real app this would write to a database.
    """
    USERS[username] = {
        "password": password,
        "role": role
    }
    print(f"User '{username}' added with role '{role}'")