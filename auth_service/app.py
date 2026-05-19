from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from auth import hash_password, verify_password, create_token

models.Base.metadata.create_all(bind=engine)

"""SQLAlchemy:

Checks: “Does this table already exist?”
If ❌ NOT exists → CREATE TABLE
If ✅ already exists → do nothing
"""

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register")
def register(username: str, password: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == username).first()
    
    if user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = models.User(
        username=username,
        hashpassword=hash_password(password)
    )

    db.add(new_user)
    db.commit()
    return {"message": "User created"}

@app.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == username).first()

    if not user or not verify_password(password, user.hashpassword):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # What is sub doing
    token = create_token({"sub": user.username})

    return {"access_token": token, "token_type": "bearer"}