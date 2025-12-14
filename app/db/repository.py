from sqlalchemy.orm import Session
from app.models.order import Order , OrderCreate


class OrderRepository:
    def __init__(self,db:Session):
        self.db = db 
    
    def add (self,order:OrderCreate):
        db_order = Order(symbol = order.symbol,
                         side=order.side,
                         price=order.price,
                         quantity = order.quantity
                         )
        self.db.add(db_order)
        self.db.commit()
        self.db.refresh(db_order)
        return db_order 
    def list(self):
        return self.db.query(Order).all()
        

    