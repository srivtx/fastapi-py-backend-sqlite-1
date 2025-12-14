# from app.db.repository import OrderRepository

# order_repo = OrderRepository()

# def get_order_repo():
#     return order_repo

from app.db.sessions import SessionLocal

def get_db():
    db = SessionLocal()
    try : 
        yield db 
    finally:
        db.close()      
