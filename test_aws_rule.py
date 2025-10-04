# Test file for AWS CloudWatch metrics namespace rule
# This should trigger the rule

# Example 1: Direct string literal starting with AWS/
namespace = "AWS/EC2"

# Example 2: String that should trigger
metric_namespace = "AWS/Lambda"

# Example 3: Should not trigger
custom_namespace = "MyApp/Metrics"

# Example 4: Should trigger
bad_namespace = "AWS/CustomMetrics"