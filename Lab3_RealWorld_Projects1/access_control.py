# --- access_control.py ---

import functools

def audit_log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(control_num, favorite_artist):
    return control_num * 3 + len(favorite_artist)

@audit_log
def validate_access(level, control_num):
    threshold = control_num * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"

# --- main.py (for Task 1) ---

# Assuming CONTROL_NUM = 2 and FAVORITE_ARTIST = "Mr. BEAN"
CONTROL_NUM = 2
FAVORITE_ARTIST = "Mr. BEAN"

access_level = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
authorization_decision = validate_access(access_level, CONTROL_NUM)

print(f"Computed Access Level: {access_level}")
print(f"Threshold Applied: {CONTROL_NUM * 5}")
print(f"Final Authorization Decision: {authorization_decision}")