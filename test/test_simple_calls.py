# Simple test for Call node detection

# Direct function calls that should trigger
result1 = set([1, 2, 3])
result2 = frozenset([4, 5, 6])
result3 = complex(1, 2)
result4 = bytes([65, 66, 67])
result5 = object()

# These should not trigger
result6 = list([1, 2, 3])
result7 = dict({'a': 1})
result8 = str("hello")