import os
DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    try:
        if not DATABASE_URL:
            return "Error: DATABASE_URL .env me nahi mili"
        return f"Database structure ready for: {DATABASE_URL}"
    except Exception as e:
        return f"Database Error: {str(e)}"
