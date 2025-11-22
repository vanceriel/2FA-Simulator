import time
import hashlib

def generate_otp(username, password, interval=15):
    # Generate a 6-digit numeric OTP based on username, password, and current time.
    # This OTP updates every 15 seconds.
    while True:
        # Use the current time window to produce a consistent OTP
        current_time = int(time.time() // interval)
        data = f"{username}{password}{current_time}".encode()
        
        # Generate a hash-based OTP, convert to an integer, then to a 6-digit numeric OTP
        hash_value = hashlib.sha256(data).hexdigest()
        otp = int(hash_value, 16) % 1000000  # Modulo to get 6-digit number
        otp = str(otp).zfill(6)  # Ensure OTP is 6 digits with leading zeros if needed
        
        print(f"Device: {otp}")
        time.sleep(interval)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("Input: python3 device.py <username> <password>")
    else:
        username, password = sys.argv[1], sys.argv[2]
        generate_otp(username, password)
