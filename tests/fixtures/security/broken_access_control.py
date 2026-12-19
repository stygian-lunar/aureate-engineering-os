# Intentional fixture only. Never import from application runtime.
def vulnerable_get_profile(requested_user_id, current_user_id):
    return {"requested_user_id": requested_user_id, "current_user_id": current_user_id}
