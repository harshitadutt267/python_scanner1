# test_insecure_password.py - Test file to trigger hardcoded weak password rules

import os
import getpass

# ❌ Noncompliant: Hardcoded weak database passwords
DB_PASSWORD = "123456"          # Weak password
ADMIN_PASSWORD = "password"     # Common weak password
ROOT_PASSWORD = "admin123"      # Another weak password
API_SECRET = "secret123"        # Weak API secret

def connect_to_db():
    import psycopg2
    
    # ❌ Multiple hardcoded weak passwords that should trigger rules
    connection = psycopg2.connect(
        dbname="testdb",
        user="admin",
        password="123456",      # Direct hardcoded weak password
        host="localhost"
    )
    return connection

def connect_to_db_alternative():
    import psycopg2
    
    # ❌ Using weak password variable
    connection = psycopg2.connect(
        dbname="testdb",
        user="admin", 
        password=DB_PASSWORD,   # Using weak password constant
        host="localhost"
    )
    return connection

def admin_login():
    # ❌ More weak password examples
    if user_password == "password":  # Weak comparison
        return True
    return False

def database_config():
    # ❌ Configuration with weak credentials
    config = {
        "db_user": "admin",
        "db_password": "admin123",     # Weak password in config
        "api_key": "12345678",         # Weak API key
        "secret_token": "qwerty123"    # Weak token
    }
    return config
