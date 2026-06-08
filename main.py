from fastapi import FastAPI
from expense import router as expense_router 
from income import router as income_router 
from summary import router as summary_router # 1. Import the income router
from auth import create_access_token 

app = FastAPI()

# Include routers
app.include_router(expense_router)
app.include_router(income_router) 
app.include_router(summary_router)
      # 2. Register the income router

@app.get("/")
def home():
    return {"message": "working 123"}

@app.post("/login")
def login():
    token = create_access_token({"sub": "testuser"})
    return {
        "access_token": token,
        "token_type": "bearer"
    }

@app.post("/register")
def register(): 
    return {"message": "User registration endpoint"}