from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password.encode()[:72])

def verify_password(plain, hashed):
    return pwd_context.verify(plain.encode()[:72], hashed)