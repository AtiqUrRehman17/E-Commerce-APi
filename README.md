# FastAPI E-Commerce API

A production-ready e-commerce REST API built with FastAPI, featuring JWT authentication, role-based access control (RBAC), and full CRUD operations for products and categories.

## 🚀 Features

- **User Authentication & Authorization**
  - JWT token-based authentication
  - Role-based access (User vs Admin)
  - Secure password hashing with bcrypt
  - Token expiration and validation

- **User Management**
  - User registration and login
  - Get current user profile
  - Admin can view all users

- **Product Management**
  - List all products with filtering options
  - View single product details
  - Admin-only: Create, update, delete products
  - Category-based organization

- **Category Management**
  - List all categories (all authenticated users)
  - Admin-only: Create categories

- **API Features**
  - Automatic interactive documentation (Swagger UI & ReDoc)
  - Request validation with Pydantic
  - Database ORM with SQLAlchemy
  - CORS support for frontend integration
  - Filtering, pagination, and sorting

## 🛠️ Technology Stack

- **Framework**: FastAPI 0.104.1
- **Database**: SQLite (with SQLAlchemy ORM)
- **Authentication**: JWT (PyJWT 2.8.0)
- **Password Hashing**: Bcrypt via Passlib
- **Server**: Uvicorn
- **Language**: Python 3.13

## 📋 Prerequisites

- Python 3.8 or higher
- SQLite database (or any SQLAlchemy-supported database)
- pip package manager

## 🔧 Installation & Setup

### Project Structure

```fastapi-ecommerce-project/
├── app/
│   ├── __init__.py           # Package initializer
│   ├── main.py               # Application entry point
│   ├── database.py           # Database configuration
│   ├── models.py             # SQLAlchemy ORM models
│   ├── schemas.py            # Pydantic validation schemas
│   ├── auth_utils.py         # Authentication utilities
│   ├── dependencies.py       # Dependency injections
│   └── routers/
│       ├── __init__.py
│       ├── auth.py           # Authentication routes
│       ├── users.py          # User management routes
│       └── products.py       # Product & category routes
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables
└── run.py                    # Application runner
```

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd fastapi-ecommerce-project
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
myenv\Scripts\activate  # On Windows
source myenv/bin/activate  # On macOS/Linux
```
#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```
### 4. Configure Environment Variables
Create a `.env` file in the project root with the following content:

```env  
SECRET_KEY=your_secret_key
ALGORITHM=your_algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=your_token_expiry_time
``` Replace the values with your actual configuration.

### 5. Run the Application


``` bash python run.py
```
The API will be available at `http://127.0.1:8000`.
## 📖 API Documentation
- Swagger UI: `http://127.0.1:8000/docs`
- ReDoc: `http://127.0.1:8000/redoc`
- OpenAPI JSON: `http://127.0.1:8000/openapi.json`
## 🧪 Testing
To run tests, use the following command:

```bash
python -m pytest
```
## 📝 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
## 🤝 Contributing
Contributions are welcome! Please fork the repository and create a pull request with your changes. For major changes, please open an issue first to discuss what you would like to change.
## 📞 Contact
For any questions or support, please contact [atiqurrehmandatascientist@gmail.com](mailto:atiqurrehmandatascientist@gmail.com)

