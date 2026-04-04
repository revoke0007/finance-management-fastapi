from fastapi import FastAPI
from app.database import engine, Base
from app.routes import users, records, dashboard, auth

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return{"message":"api running"}