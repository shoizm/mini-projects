import sys
from pathlib import Path

passwords = {}

PASSWORD = Path(__file__).parent / "passwords.txt"


def createPassword():
    site = input("\nEnter a website for this password:\n")
    encryption = input("\nEnter a password to be added:\n")
    passwords[site] = encryption
    print(f"Password saved for {site}.\n")


def removePassword():
    if not passwords:
        print("\n[ERROR] Could not find passwords stored.")
        return

    site = input("\nEnter a site to remove the password:\n")

    if site not in passwords:
        print("[ERROR] Site not found\n")
        return

    del passwords[site]
    print("Saved password removed.\n")


def editPassword():
    if not passwords:
        print("\n[ERROR] Could not find passwords stored.\n")
        return

    site = input("\nEnter a website to edit the password: \n")

    if site not in passwords:
        print("[ERROR] Site not found")
        return

    edit_password = input("\nEnter new password\n")
    passwords[site] = edit_password

    print(f"\nPassword changed for {site}.\n")


def listPassword():    
    if not passwords:
        print("\n[ERROR] There is currently no saved passwords.")
        return

    print("\n=== SAVED PASSWORDS ===")
    for site, encryption in passwords.items():
        print(f"\nSite: {site} \nPassword: {encryption}")


def savePassword():
    with open(PASSWORD, "w") as f:
        for site, encryption in passwords.items():
            f.writelines(f"{site}: {encryption}\n")


def loadPassword():
    try:
        with open(PASSWORD, "r") as f:
            lines = f.readlines()
            
        for line in lines:
            line = line.strip().split(": ", 1)
            passkey = line
            
            if len(passkey) >= 2:
                passwords[passkey[0]] = passkey[1]
            
    except FileNotFoundError:
        with open(PASSWORD, "x"):
            print("File not found, creating new txt file...")

loadPassword()

while True:
    print("""
\n
=== PASSWORD MANAGER ===
1. Create Password
2. Remove Password
3. Edit Password
4. List of Passwords
5. Save Changes & Exit\n
        """)

    try:
        action = int(input("Enter Action (1-5): \n"))
    except ValueError:
        print("[ERROR] Enter a valid action.", file=sys.stderr)
        continue

    if action == 1:
        createPassword()

    elif action == 2:
        removePassword()

    elif action == 3:
        editPassword()

    elif action == 4:
        listPassword()

    elif action == 5:
        print("\nSaved and Exited the program!")
        savePassword()
        break

    elif action == 6:
        savePassword()
