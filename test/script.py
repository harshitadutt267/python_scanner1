# test_inconsistent_return.py

def check_number(n):
    if n > 0:
        return "Positive"   # returns a value here
    elif n < 0:
        return "Negative"   # returns a value here
    else:
        pass  # <-- no return here, inconsistent
