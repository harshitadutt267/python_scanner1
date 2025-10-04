# test_duplicate_field.py

class Person:
    # This field has the same name as the class → should trigger the rule
    Person = 42  

    def __init__(self, age):
        self.age = age
