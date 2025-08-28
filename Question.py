import random

user_input = input("Enter rock/paper/scissor:").lower()
options = ["rock","paper","scissor"]
a = random.choice(options)

if a == "rock":
			if user_input == "rock":
				print("draw!")
			elif user_input == "paper":
				print("computer selected rock! You won!")
			elif user_input == "scissor":
				print("computer selected rock! You lost!")
elif a == "scissor":
			if user_input == "rock":
				print("computer selected scissor! You won!")
			elif user_input == "paper":
				print("computer selected scissor! You lost!")
			elif user_input == "scissor":
				print("draw!")
elif a == "paper":
			if user_input == "rock":
				print("computer selected paper! You lost!")
			elif user_input == "paper":
				print("draw!")
			elif user_input == "scissor":
				print("computer selected paper! You won!")