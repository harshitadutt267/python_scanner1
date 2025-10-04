# Test file for AWS IAM policies scope rule
# This should trigger violations for overly broad permissions

# Example 1: Wildcard action - should trigger
iam_policy = {
    "Action": "*",  # Too broad - allows all actions
    "Resource": "arn:aws:s3:::my-bucket/*"
}

# Example 2: Wildcard resource - should trigger  
another_policy = {
    "Action": "s3:GetObject",
    "Resource": "*"  # Too broad - allows access to all resources
}

# Example 3: Both wildcards - should trigger both
bad_policy = {
    "Action": "*",
    "Resource": "*"
}

# Example 4: Specific permissions - should not trigger
good_policy = {
    "Action": "s3:GetObject", 
    "Resource": "arn:aws:s3:::my-bucket/folder/*"
}

# Example 5: String containing wildcard but not exact match
partial_wildcard = "s3:*"  # Should not trigger with ^\\*$ pattern