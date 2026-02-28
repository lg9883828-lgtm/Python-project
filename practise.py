import random
number = random.randint(1,6)
attempt = 0
max_attempt = 6

while attempt < max_attempt:
    Guess = int(input("Enter a number between 1 to 6: "))
    attempt += 1
    if Guess>number:
        print("Too High")
    elif Guess<number:
        print("Too Low")
    else:
        print("Congratulations! You guessed the number in", attempt, "attempts.")
        break
    if attempt != max_attempt:           

        print("You have", max_attempt - attempt, "attempts left.")
