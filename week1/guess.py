import random

number = random.randint(1,20)
tries = 0

while True:
    guess = int(input("Guess karo (1_20): "))
    tries += 1
    if guess < number:
        print("Bada number socho")
    elif guess > number:
        print (" chhota number socho")
    else:
        print(f"sahi! {tries} koshish me mil gaya")
        break