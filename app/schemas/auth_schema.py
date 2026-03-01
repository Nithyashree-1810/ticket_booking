from pydantic import BaseModel, EmailStr 
class RegisterSchema(BaseModel): 
    email: EmailStr 
    password: str 
    role: str # customer, organizer,admin 
    
class LoginSchema(BaseModel): 
    email: EmailStr 
    password: str 
class TokenResponse(BaseModel): 
    access_token: str 
    token_type: str = "bearer" 