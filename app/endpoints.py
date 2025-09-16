from fastapi.routing import APIRouter
from fastapi import Depends, HTTPException,status, Request
from jose import JWTError, jwt
from app.auth import ALGORITHM, SECRET_KEY
from app.crud import create_expense, create_user, expense_details, get_user_by_username
from .db import session_local
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

router = APIRouter()

#db
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def verify_pass(plain_pass, hash_pass):
    return pwd_context.verify(plain_pass, hash_pass)

def get_password_hash(password):
    return pwd_context.hash(password)


# Auth dependencies
def get_current_user(token: str = Depends(oauth2_scheme), db = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = get_user_by_username(db, username=username)
    if user is None:
        raise credentials_exception
    return user

#health check api
@router.get('/health')
async def health_check():
    return {"message":"check!"}

#post user
@router.post('/user')
async def post_user(request:Request, db = Depends(get_db)):
    body = await request.json()
    username = body.get('username')
    password = body.get('password')
    email = body.get('email')
    salary = body.get('salary')
    hash_password = get_password_hash(password)
    res = create_user(email, salary, username,hash_password,db)
    return res


#post expense
@router.post('/create_expense')
async def add_expen(request:Request, db = Depends(get_db)):
    body = await request.json()
    user_id = request.query_params.get('user_id')
    res = create_expense(db, body, user_id)
    return res


#expense details
@router.get('/expense_details/{id}')
async def get_expense(id, db = Depends(get_db)):
    res = expense_details(id, db)
    return res