# Intentional fixture only. Never import from application runtime.
def vulnerable_query(user_input):
    return "SELECT * FROM users WHERE name = '" + user_input + "'"
