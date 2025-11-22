1. Running device.py to start OTP generator

Enter Terminal

cd Desktop (or folder that contains device.py and connect.py files)

Input: (To generate OTPs)
python3 device.py <username> <password>



2. Running connect.py to create new users and validate users

Open a new Terminal window

cd Desktop (or folder that contains device.py and connect.py files)

Input: (To create a new user)
python3 connect.py <username> new

Passwords.txt will be generated to store new users' passwords

Input: (To authenticate an existing user)
python3 connect.py <username> <password> <otp>



3. Notes:
Password complexity requirements: At least 6 alphanumeric characters
Dependencies: Requires Python 3, no additional packages.