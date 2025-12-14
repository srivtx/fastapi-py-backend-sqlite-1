# main.py

from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api.orders import router as orders_router
from app.db.sessions import Base, engine





@asynccontextmanager
async def lifespan(app: FastAPI):
    # ✅ STARTUP: runs when app starts
    Base.metadata.create_all(bind=engine)
    # You can print/log if you want:
    # print("✅ DB tables created")

    # This yield hands control to FastAPI to start serving requests
    yield

    # 🧹 SHUTDOWN: runs when app is stopping
    # For this simple example, nothing to clean up.
    # But here you could close DB connections, flush caches, etc.
    # print("🧹 App shutting down...")


# Attach lifespan to FastAPI
app = FastAPI(title="Order Service", lifespan=lifespan)


@app.get("/")
def health_check():
    return {"status": "ok"}


app.include_router(orders_router, prefix="/orders", tags=["orders"])
