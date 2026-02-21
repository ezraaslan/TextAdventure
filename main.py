# import the libraries
import time
import random

# variables
health = 100 # this is an integer
attack = 1.5 # this is a float
name = "Orpheus" # this is a string
first_time_playing = False # this is a boolen (true/false)

monster_health = 1.5
monster_attack = 100

# intro
print("Hello, " + name)
print("Welcome to your first text adventure! This game is all about fighting monsters. Let's practice!")

# get a random integer
number = random.randint(0, 5)

# wait for that long
time.sleep(number)

print("The monster has 10 health.")

# get input from the player
choice = input("Press 'a' to attack and 'd' to defend.")

# if/else conditions
if choice == "a": # check if player attacked
    print("You attacked!")
    monster_health -= attack # deal damage
    print(f"Monster health: {monster_health}")

elif choice == "d": # check if player defended
    print(f"You defended, but the monster got you anyway!")
    health -= monster_attack
    print(f"Health: {health}")

# check if player won or lost
if health <= 0:
    print("YOU LOST")

else:
    print("YOU WON")
