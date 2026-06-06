# Greet the user
print("Hey there! I'm ChatBuddy.")
print("Before we start, what's your name?")

# Get user input
name = input()

# Respond to the user's name
print(f"Welcome, {name}! It's great to have you here.")

# Ask a question
print("What's your favorite hobby? (gaming/reading)")
hobby = input().lower()

# Use conditional statements to respond based on input
if hobby == "gaming":
    print("Nice! Gaming is a great way to have fun and relax.")
elif hobby == "reading":
    print("Awesome! Reading helps you learn and explore new worlds.")
else:
     print(f"{hobby.capitalize()} sounds like an interesting hobby!!")

# End the conversation
print(f"Thanks for chatting with me, {name}. Have a wonderful day ahead!")