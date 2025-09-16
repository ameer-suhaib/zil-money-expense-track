from app.endpoints import get_password_hash
from app.models import User, Expense
from fastapi.responses import JSONResponse

#details user
def get_user_by_username(db, username: str):
    return db.query(User).filter(User.username == username).first()

#post user
async def create_user(username ,email, salary, password,db):
    user = get_user_by_username(db,username)
    if user:
        return {"message":"user already exist"}
    hashed_password  = get_password_hash(password)
    new_user = User(email = email, salary = salary, username=username, password=hashed_password)
    if new_user:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {"message":"user added"}



#expense
async def create_expense(db, body, user_id):
    if not user_id:
        return JSONResponse(status_code=400, details = {"status_code":400, "message":"User not found!!"})
    exp_name = body.get('exp_name')
    amount = body.get('amount')
    category = body.get('category')
    if amount < 0:
        return {"message":"please enter a positive number"}
    expense = Expense(user_id = user_id, exp_name =exp_name, amount = amount, category = category)
    if expense:
        db.add(expense)
        db.commit()
        db.refresh(expense)
        return {"status_code":200, "message":"Expense added sucess!!"}
    return {"status_code":400, "message":"Something went wrong!!"}



async def expense_details(id, db):
    expense = db.query(Expense).filter(Expense.id == id).first()
    if expense:
        return expense
    return []