from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr
import bcrypt
from sqlalchemy import text
from database import db

app = FastAPI()


@app.options("/signup")
@app.options("/login")
@app.options("/states")
async def options_handler():
    return JSONResponse(content={}, status_code=200)



class SignupRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str



@app.post("/signup")
def signup(request: SignupRequest):
    result = db.execute(
        text("SELECT id FROM users WHERE email = :email"),
        {"email": request.email}
    )
    if result.fetchone():
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_pw = bcrypt.hashpw(request.password.encode('utf-8'), bcrypt.gensalt())
    db.execute(
        text("INSERT INTO users (full_name, email, password_hash) VALUES (:full_name, :email, :password_hash)"),
        {"full_name": request.full_name, "email": request.email, "password_hash": hashed_pw}
    )
    db.commit()
    user = db.execute(
        text("SELECT id FROM users WHERE email = :email"),
        {"email": request.email}
    ).fetchone()
    return {"message": "User created successfully", "user_id": user[0]}


@app.post("/login")
def login(request: LoginRequest):
    result = db.execute(
        text("SELECT id, full_name, email, password_hash FROM users WHERE email = :email"),
        {"email": request.email}
    ).fetchone()
    
    if not result:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    

    print(f"Stored hash: {result[3]}")
    print(f"Input password: {request.password}")
    
    # Checking the password
    try:
        stored_hash_bytes = result[3].encode('utf-8') if isinstance(result[3], str) else result[3]
        password_bytes = request.password.encode('utf-8')
        
        if bcrypt.checkpw(password_bytes, stored_hash_bytes):
            return {
                "message": "Login successful",
                "user": {"id": result[0], "full_name": result[1], "email": result[2]}
            }
        else:
            raise HTTPException(status_code=401, detail="Invalid email or password")
    except Exception as e:
        print(f"Password check error: {e}")
        raise HTTPException(status_code=401, detail="Invalid email or password")



@app.get("/states")
def get_states():
    result = db.execute(text("SELECT * FROM states")).fetchall()
    states = []
    for s in result:
        states.append({
            "id": s[0],
            "name": s[1],
            "capital": s[2],
            "region": s[3],
            "slogan": s[4],
            "population": s[5],
            "landmarks": s[6]
        })
    return states