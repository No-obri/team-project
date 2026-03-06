def add(a, b):
    """Simple addition function (will be tested)."""
    return a + b

if __name__ == "__main__":
    print("Hello from Secure Software Project!")
    print("2 + 3 =", add(2, 3))

def login(username, password):
    """Dummy login for demonstration."""
    if username == "admin" and password == "secure123":
        return "Login successful"
    return "Invalid credentials"
