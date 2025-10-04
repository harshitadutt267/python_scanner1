# Test file with various rule violations for scanner validation

import hashlib
import random
import re
import sqlite3
from sklearn.pipeline import Pipeline

# Test 1: Field name duplicates class name
class Person:
    def __init__(self, name, age):
        self.name = name  # This should trigger field-class name conflict
        self.age = age
        self.Person = "Person"  # This should trigger field-class name conflict

# Test 2: Field name duplicates class name (different class)
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.Vehicle = "Vehicle"  # This should trigger field-class name conflict

# Test 3: Hardcoded IP addresses (should trigger)
def network_config():
    server_ip = "192.168.1.100"  # Should trigger hardcoded IP rule
    backup_ip = "10.0.0.1"      # Should trigger hardcoded IP rule  
    dns_ip = "8.8.8.8"          # Should trigger hardcoded IP rule

# Test 4: Weak cryptographic algorithms
def crypto_functions():
    # MD5 usage (weak)
    hash_md5 = hashlib.md5(b"test").hexdigest()
    
    # Weak cipher mention
    cipher = "DES-CBC"
    algorithm = "RC4"

# Test 5: Insecure random usage
def random_functions():
    # These should trigger insecure random rules
    value1 = random.random()
    value2 = random.randint(1, 100)
    value3 = random.choice([1, 2, 3])

# Test 6: Hardcoded credentials (should trigger)
def database_config():
    password = "admin123"
    api_key = "sk-1234567890abcdef"
    secret_token = "secret123"

# Test 7: SQL injection vulnerability patterns
def database_query(user_input):
    query = f"SELECT * FROM users WHERE name = '{user_input}'"
    return query

# Test 8: Regular expression issues
def regex_patterns():
    # Should trigger regex-related rules
    pattern = re.compile(r".*")  # Overly broad pattern
    bad_pattern = re.compile(r"(a|)")  # Empty alternative
    
    if pattern.match("test"):
        print("Match found")

# Test 9: Pandas chaining (should NOT trigger after our fix)
def data_processing():
    import pandas as pd
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    result = df.fillna(0).dropna().groupby('category').sum().reset_index()
    return result

# Test 10: Function naming issues
def BadFunctionName():  # Should trigger naming convention
    pass

def another_BadName():  # Should trigger naming convention  
    pass

# Test 11: Missing test skip reasons
import pytest

@pytest.mark.skip()  # Should trigger missing reason rule
def test_without_reason():
    pass

@pytest.mark.skip(reason="Not implemented yet")  # Should NOT trigger
def test_with_reason():
    pass

# Test 12: Pipeline parameter modification (should NOT trigger after our fix)
def sklearn_pipeline():
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.preprocessing import StandardScaler
    
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('classifier', RandomForestClassifier())
    ])
    pipeline.set_params(classifier__n_estimators=100)  # This should be OK now

# Test 13: Complex class with iterator
class DataContainer:
    def __init__(self, data):
        self.value = data  # Simple attribute, should not trigger pandas rule

    def __iter__(self):
        return iter(self.data)

# Test 14: Function calls that should not trigger pipeline rule
def generate_token():
    # Dummy implementation for testing
    return "dummy_token"

def test_functions():
    person = Person("John", 30)
    vehicle = Vehicle("Toyota", "Camry")
    
    token = generate_token()
    encrypted = encrypt_data("sensitive")
    connection = connect_to_database("localhost")
    
    print("Person created")
    print("Vehicle created") 
    print("Operations completed")