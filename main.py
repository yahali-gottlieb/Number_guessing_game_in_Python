import random
import argparse

parser = argparse.ArgumentParser(description= "Hi! Welcome to the Number Guessing Game. You have 7 chances to guess the number.")
parser.add_argument('--low', type=int, help='Enter the Lower Bound')
parser.add_argument('--high', type=int, help='Enter the Upper Bound')
parser.add_argument('--start', action='store_true', help='Start the game')
args = parser.parse_args()

low = args.low if args.low is not None else int(input("Enter the Lower Bound: "))
high = args.high if args.high is not None else int(input("Enter the Upper Bound: "))

print(f"\nYou have 7 chances to guess the number between {low} and {high}. Let's start!")

num = random.randint(low, high) 
ch = 7                        # Total allowed chances
gc = 0                        # Guess counter

while gc < ch:
    gc += 1
    guess = int(input('Enter your guess: '))

    if guess == num:
        print(f'Correct! The number is {num}. You guessed it in {gc} attempts.')
        break

    elif gc >= ch and guess != num:
        print(f'Sorry! The number was {num}. Better luck next time.')

    elif guess > num:
        print('Too high! Try a lower number.')

    elif guess < num:
        print('Too low! Try a higher number.')
        

    


