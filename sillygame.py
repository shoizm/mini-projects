import asyncio
import random
import time

#economy
VALUE_SCALE = 5000
bal = 0
inventory = 0
#cooldown
cooldown_duration = 3
last_input = 0

fishes = [
    ("areziumfish", 2.5),
    ("shofish", 0.67),
    ("notafish", 1.3),
    ("kindafish", 3.5),
    ("streeterfish", 5.5),
    ("netherfish", 12.3),
    ("hajimefish", 25.5)
    ]

def fish():
    global bal
    
    items, weights = zip(*fishes)
    
    fish_name, fish_weight = random.choices(fishes, weights = weights, k=1)[0]
    price = VALUE_SCALE /  fish_weight
    bal = bal + round(price)
    
    print(f"You caught a {fish_name}!")
    return

def shop():
    print("not available yet")
    
def balance():    
    print(f"Balance: {bal}")
    
def inventory():
    print("test")
    
def sell():
    print("test")    
    
def menu():
    print("""
===== Fishing Quest =====
        
1. Fish
2. Shop
3. Check Balance
""")
    
while True:
    menu()
    
    try:
        option = int(input("Choose an Option: "))
    except ValueError:
        print("[ERROR] Unknown action, please try entering a number.")
        continue
        
    
    if option == 1:
        time.sleep(1.3)
        fish()
        
        cooldown = time.time()
        wait = cooldown - last_input
    
        if wait < cooldown_duration:
            secs = round(cooldown_duration - wait, 1.3)
            print(f"[COOLDOWN] Wait {secs} second.")
        else:
            last_input = cooldown
        
    elif option == 2:
        shop()
        
    elif option == 3:
        balance()
    
    elif option == 4:
        inventory()
        
    else:
        print("[ERROR] Unknown Action, Please choose from the menu!")