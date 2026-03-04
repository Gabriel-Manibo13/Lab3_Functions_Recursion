# --- recursive_shutdown.py (Task 2) ---

import functools

def audit_log_shutdown(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Authorization Started") # Reusing the message as per problem description
        result = func(*args, **kwargs)
        print("Authorization Completed") # Reusing the message as per problem description
        return result
    return wrapper

@audit_log_shutdown
def signal_shutdown(power):
    if power <= 0:
        return 0  # Base case
    print(f"Print current signal strength: {power}")
    return 1 + signal_shutdown(power - 1) # Count recursive calls