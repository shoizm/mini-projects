import random
import sys

while True:
    try:
        number = int(input("\nTry to guess a number from 0-10: "))
        random_number = random.randint(0,10)
        
        if number == random_number:
            print("\nYou guessed the number right!")
            break
        if not (0 <= number <= 10):
            print("\n[ERROR] The entered number is not inside the range limit! (0-10)", file=sys.stderr)
            continue
        else:
            print("\n[FAIL] The number was:",  random_number)
            
    except ValueError:
        print("\n[ERROR] Make sure to type only numbers or within the limit.", file=sys.stderr)