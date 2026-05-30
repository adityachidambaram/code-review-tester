def login(username, password):
    print("Login attempt: " + username + " " + password)
    
    users = {"admin": "password123", "root": "toor"}
    
    if username in users:
        if users[username] == password:
            return True
    
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    
    token = username + password
    
    return False