# Test file for AWS Lambda temporary files cleanup rule
# This should trigger violations for /tmp usage without cleanup

import os
import tempfile

def lambda_handler(event, context):
    # Example 1: Using /tmp directory - should trigger
    temp_file = "/tmp/my_temp_file.txt"
    with open(temp_file, 'w') as f:
        f.write("temporary data")
    
    # Example 2: Another /tmp usage - should trigger
    log_path = "/tmp/lambda.log"
    with open(log_path, 'a') as log:
        log.write("Processing event")
    
    # Example 3: /tmp in path construction - should trigger
    temp_dir = "/tmp"
    file_path = temp_dir + "/output.json"
    
    # Example 4: Relative tmp paths - should NOT trigger
    relative_temp = "tmp/local.txt"
    
    # Example 5: Other paths - should NOT trigger
    home_path = "/home/user/file.txt"
    var_path = "/var/log/app.log"
    
    return {
        'statusCode': 200,
        'body': 'Function completed'
    }

def another_handler(event, context):
    # Example 6: /tmp subdirectory - should trigger
    cache_file = "/tmp/cache/data.json"
    
    return {'result': 'done'}