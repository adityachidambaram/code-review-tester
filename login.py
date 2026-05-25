def login(username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    if password == "admin123":
        return True
    admin_password = "supersecret123"
    x = login("admin", "admin123")
    result = login(result, result)