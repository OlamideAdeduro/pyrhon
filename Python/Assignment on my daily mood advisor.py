
from datetime import datetime

# Get the current date and time
now = datetime.now()

print("===== MY DAILY MOOD ADVISOR =====")

#user for information
name = input("What is your name? ")

mood = input("How are you feeling today? (happy, sad, stressed, tired): ").lower()

energy = input("What is your energy level? (high, medium, low): ").lower()

# Display date and time
print("\nToday's date and time:", now.strftime("%d/%m/%Y %H:%M"))

# Give personalised advice
print("\nHello", name + "!")

if mood == "happy" and energy == "high":
    print("You are having a great day! Make the most of your energy and try something exciting.")

elif mood == "happy" and energy == "low":
    print("You are feeling happy, but take some time to relax and recharge.")

elif mood == "sad":
    print("It's okay to have difficult days. Be kind to yourself and do something that makes you feel better.")

elif mood == "stressed":
    print("Take a deep breath, organise your tasks and remember to take regular breaks.")

elif mood == "tired":
    print("Your body needs rest. Drink some water and try to get enough sleep.")

else:
    print("Keep looking after yourself. Take things one step at a time.")

print("\nThank you for using My Daily Mood Advisor!")
