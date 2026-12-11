from jose import jwt

from app.token import create_access_token
from app.config import settings


# Simulate a user ID
user_id = 1

# Create token payload
data = {"sub": str(user_id)}

# Generate JWT
token = create_access_token(data)

print("Generated JWT:")
print(token)


# Decode JWT to inspect payload
decoded = jwt.decode(
    token,
    settings.SECRET_KEY,
    algorithms=[settings.ALGORITHM]
)

print("\nDecoded payload:")
print(decoded)