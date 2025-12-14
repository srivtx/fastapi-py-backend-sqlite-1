# from pydantic import BaseModel, Field
# from enum import Enum

# class OrderSide(str, Enum):
#     buy = "buy"
#     sell = "sell"

# class Chain(str,Enum) :
#     eth = "eth"
#     arb = "arbitrum"
#     bin = "binance"

# class OrderCreate(BaseModel):
#     symbol: str
#     side: OrderSide
#     price: float = Field(gt=0)
#     quantity: float = Field(gt=0)

# class OrderCreateNew(BaseModel):
#     symbol:str 
#     side:OrderSide
#     price: float  = Field(gt=0)
#     quantity: float = Field(gt=0)
#     chain:Chain


from enum import Enum
from pydantic import BaseModel,Field
from sqlalchemy import Column , Integer , String , Float
from app.db.sessions import Base

class OrderSide(str , Enum):
    buy = "buy"
    sell = "sell"

class Order(Base) :
    __tablename__ = "orders"

    id = Column(Integer,primary_key=True , index= True)
    symbol = Column(String , index=True)
    side = Column(String)
    price = Column(Float)
    quantity = Column(Float)

class OrderCreate(BaseModel):
    symbol:str 
    side:OrderSide
    price:float = Field(gt=0)
    quantity:float = Field(gt=0)

