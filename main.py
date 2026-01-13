import os

print("Hello from CI/CD Pipeline")
print("TEST_NUMBER =", os.getenv("TEST_NUMBER", "not set"))
