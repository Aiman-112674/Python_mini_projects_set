import random

secret_num = random.randint(1,1000)
max_attempts = 10
attempts = 0

print("🎯 Welcome  To Number Guessing Game!")
print("I am thinking of a number between 1 and 1000. Can you guess it?")
print(f"You have {max_attempts} attempts. Good luck! \n ")

while attempts<max_attempts:
    try:
        guess = int (input(f"Attempt {attempts+1}: Enter your guess: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        continue
    attempts+= 1
    difference = abs (secret_num-guess)

    if guess < secret_num:
         if difference < 20:
            print("📉 Too low! but you're very close!.")
         else:
            print("📉 Too low!")
    elif guess > secret_num:
         if difference < 20:
            print("📈 Too High! but you're very close!.")
         else:
            print("📈  Too High!.")
        
    else :
        print(f"🎉 Correct! You guessed it in {attempts} attempt")
        break
else :
      print(f"😢 Out of attempts! The number was {secret_num}.")