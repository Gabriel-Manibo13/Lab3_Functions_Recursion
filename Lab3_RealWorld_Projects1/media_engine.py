#media_engine
import functools

# 1. The @monitor decorator
def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Processing Started")
        return func(*args, **kwargs)
    return wrapper

# 2. The play_count_stream generator (Simulating Recursion)
@monitor
def play_count_stream(power):
    # Base Case Condition: power <= 0
    while power > 0:
        yield power
        power -= 2  # Decrementing by 2 to ensure exactly 5 calls/iterations

# --- Adjusted Logic ---
CONTROL_NUM = 2
SIGNAL_STRENGTH = "Mr. BEAN" # Changed from FAVORITE_ARTIST
computed_stream_limit = CONTROL_NUM + len(SIGNAL_STRENGTH)

generated_play_counts = []
total_plays_sum = 0
number_of_records_processed = 0

# Calling the generator with the limit of 10
stream_generator = play_count_stream(computed_stream_limit)

for play_count in stream_generator:
    generated_play_counts.append(play_count)
    total_plays_sum += play_count
    number_of_records_processed += 1

print("=" * 40)
print(f"Control Num: {CONTROL_NUM}")
print(f"Signal Strength: {SIGNAL_STRENGTH}")
print(f"Base Case Condition: power <= 0")
print(f"Generated Play Counts: {generated_play_counts}")
print(f"Total Plays: {total_plays_sum}")
print(f"Total Recursive Calls: {number_of_records_processed}")
print("=" * 40)