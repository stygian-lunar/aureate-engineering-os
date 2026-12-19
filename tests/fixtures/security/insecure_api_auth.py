# Intentional fixture only. Never import from application runtime.
def vulnerable_api_handler(provided_token, expected_token):
    return provided_token == expected_token
