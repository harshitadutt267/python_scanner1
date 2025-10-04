# Test file for function naming rule
# This should trigger the function naming rule (uppercase start)

def BadFunctionName():  # Should trigger - starts with uppercase
    pass

def good_function_name():  # Should not trigger
    pass

def AnotherBadOne():  # Should trigger
    return "test"