import time
import os
import sys

os.system('cls' if os.name == 'nt' else 'clear')
print("Loading Kernel...")
time.sleep(1.13)
print("Kernel Loaded.")
time.sleep(0.5)
print("Starting Kernel...")
time.sleep(1.13)
print("Kernel Started.")
time.sleep(0.5)

print("\nWelcome to Python OS v1.0")
username = input("Please enter your username: ")
password = input("Please enter your password: ")

if username == "admin" and password == "admin":
    print("Access granted. Welcome, admin!")
    time.sleep(1)
    print("Loading system...")
    time.sleep(1)
    print("System loaded successfully.")
else:
    print("Access denied! Invalid username or password.")
    time.sleep(1)
    print("Shutting down...")
    sys.exit()

while True:
    cmd = input(">>> ").strip()
    cmd_lower = cmd.lower()

    if cmd_lower == "help":
        print("Commands: help, clear, time, ~echo [text], calc, exit")
    elif cmd_lower == "clear":
        os.system('cls' if os.name == 'nt' else 'clear')
    elif cmd_lower == "time":
        print("Time: ", time.strftime("%H:%M:%S"))
    elif cmd_lower.startswith("~echo "):
        print(cmd[6:])
    elif cmd_lower == "calc":
        print("--- Calculator (Type 'back' to return) ---")
        while True:
            expr = input("calc> ").strip()
            if expr.lower() == "back":
                break
            try:
                allowed = set("0123456789+-*/(). ")
                if set(expr).issubset(allowed) and expr != "":
                    print("Result:", eval(expr))
                else:
                    print("Invalid math expression!")
            except Exception:
                print("Math Error!")
    elif cmd_lower == "exit":
        print("Exiting...")
        time.sleep(1)
        break
    else:
        print("Unknown command:", cmd)
