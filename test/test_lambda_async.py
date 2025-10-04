# Test file for AWS Lambda async function rule
# This should trigger violations for async Lambda handlers

# Example 1: Async Lambda handler - should trigger
async def lambda_handler(event, context):
    """This is an async Lambda handler - VIOLATION"""
    return {
        'statusCode': 200,
        'body': 'Hello from async Lambda!'
    }

# Example 2: Another async handler - should trigger
async def my_handler(event, context):  
    """Another async handler - VIOLATION"""
    await some_async_operation()
    return {'result': 'success'}

# Example 3: Regular sync handler - should NOT trigger
def good_lambda_handler(event, context):
    """This is a proper sync Lambda handler - OK"""
    return {
        'statusCode': 200,
        'body': 'Hello from sync Lambda!'
    }

# Example 4: Async utility function - should trigger (any async function)
async def helper_function():
    """Async utility function - VIOLATION if checking all async functions"""
    await asyncio.sleep(1)
    return "done"

# Example 5: Regular utility function - should NOT trigger
def sync_helper():
    """Regular function - OK"""
    return "result"