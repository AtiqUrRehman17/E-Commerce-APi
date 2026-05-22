from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, users, products

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce API",
    description="FastAPI E-commerce with authentication and role-based access",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to E-commerce API",
        "docs": "/docs",
        "endpoints": {
            "auth": "/auth/register, /auth/login",
            "products": "/products",
            "users": "/users/me"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}