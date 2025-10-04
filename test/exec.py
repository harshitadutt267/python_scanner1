# test_dynamic_code_execution.py

import subprocess

# ❌ Noncompliant: Dynamically executing code using exec()
code = "print('Hello from exec')"
exec(code)

# ❌ Noncompliant: Using eval() to evaluate expressions dynamically
user_input = "2 + 2"
result = eval(user_input)

# ❌ Noncompliant: Using compile() to compile code dynamically
compiled_code = compile("print('Compiled code')", '<string>', 'exec')
exec(compiled_code)

# ❌ Noncompliant: Using __import__() for dynamic imports
module_name = "os"
imported_module = __import__(module_name)

# ❌ Noncompliant: Using subprocess with shell=True (command injection risk)
subprocess.call("ls -la", shell=True)

# ❌ Noncompliant: Another subprocess with shell=True
subprocess.run("echo 'dangerous'", shell=True)

# ✅ Compliant: Safe subprocess call without shell=True
subprocess.call(["ls", "-la"])

# ✅ Compliant: Regular function call (not dynamic execution)
print("This is safe")
