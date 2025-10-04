# test_empty_functions.py

# ❌ Noncompliant: Empty function with pass
def do_nothing():
    pass


class MyClass:
    # ❌ Noncompliant: Empty method
    def method_nothing(self):
        pass
