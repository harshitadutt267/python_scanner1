# test_non_callable_call.py

# ❌ Noncompliant: Trying to call an integer (not callable)
value = 10
value()  # This should trigger "calls_should_not_be_made_to_noncallable_values"
