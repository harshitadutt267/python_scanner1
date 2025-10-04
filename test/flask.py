# test_flask_secret_key_disclosure.py

from flask import Flask
import os

app = Flask(__name__)

# ❌ Noncompliant: Hardcoded secret key in config dictionary
app.config['SECRET_KEY'] = "supersecret123"  

# ❌ Noncompliant: Hardcoded secret key directly assigned
app.secret_key = "anothersecret456"

# ❌ Noncompliant: Another hardcoded secret key
app.config['SECRET_KEY'] = "my-super-secret-key"

# ✅ Compliant: Using environment variable
# app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY')

# ✅ Compliant: Using configuration from file
# app.config.from_object('config')

@app.route("/")
def home():
    return "Flask app running with hardcoded secret key!"
