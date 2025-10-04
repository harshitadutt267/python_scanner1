# Test file for AWS Lambda JSON serializable values rule
# This should trigger violations for non-JSON serializable return values

def lambda_handler(event, context):
    # Example 1: Returning a set - should trigger
    if event.get('type') == 'set':
        return set([1, 2, 3])
    
    # Example 2: Returning complex number - should trigger
    if event.get('type') == 'complex':
        return complex(1, 2)
    
    # Example 3: Returning bytes - should trigger
    if event.get('type') == 'bytes':
        return bytes([65, 66, 67])
    
    # Example 4: Returning object - should trigger
    if event.get('type') == 'object':
        return object()
    
    # Example 5: Returning JSON serializable dict - should NOT trigger
    if event.get('type') == 'dict':
        return {'status': 'success', 'data': [1, 2, 3]}
    
    # Example 6: Returning JSON serializable list - should NOT trigger
    if event.get('type') == 'list':
        return [1, 2, 3, "hello"]
    
    # Example 7: Returning string - should NOT trigger
    return "Hello World"

def another_handler(event, context):
    # Example 8: Returning frozenset - should trigger
    return frozenset([1, 2, 3])

def helper_function():
    # Example 9: This should NOT trigger (not a lambda handler context)
    return set([1, 2, 3])