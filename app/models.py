from sqlalchemy import Column, Integer, String, DateTime, func, Float, Enum, ForeignKey
from .db import Base
import enum
from sqlalchemy.orm import relationship

class CategoryEnum(enum.Enum):
    FOOD=  "food"
    TRANSPORT = "transport"
    ENTERTAINMENT = "entertainment"
    UTILITIES = "utilities"
    OTHER = "other"

#model user
class User(Base):
    __tablename__ = "users" 
    id = Column(Integer, primary_key=True)
    username = Column(String, index=True)
    email = Column(String, unique=True)
    password = Column(String)
    salary = Column(Float)

    expenses = relationship("Expense", back_populates="user")


class Expense(Base):
    __tablename__ = "expense" 
    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey("users.id"))
    exp_name = Column(String, index=True)
    amount = Column(Integer)
    category = Column(Enum(CategoryEnum), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


    users = relationship("User", back_populates="expenses")