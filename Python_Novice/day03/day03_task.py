# Day 3 Task: The Power Booster
import random

# 1. Random Greeting
greetings = ["System Online", "Greetings Human", "AI Assistant ready"]
print(random.choice(greetings))

# 2. Define the power booster function
def ai_booster(number):
    """Multiplies the input number by 10."""
    return number * 10

# 3. Test your function!
my_number = 5
boosted = ai_booster(my_number)
print(f"Original: {my_number}, Boosted: {boosted}")
