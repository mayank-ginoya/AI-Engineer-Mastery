# Day 4 Task: The Inventory System

# 1. Create a list called 'gadgets'
gadgets = ["Drone", "Scanner", "Laser"]

# 2. Create a dictionary called 'bot_profile'
bot_profile = {
    "name": "Sparky",
    "skill": "Welding",
    "battery_level": 85
}

# 3. Add "Rocket" to the gadgets list
gadgets.append("Rocket")

# 4. Update battery level to 100
bot_profile["battery_level"] = 100

# 5. Print the second gadget (Index 1) and the bot's skill
print(f"Second Gadget: {gadgets[1]}")
print(f"Bot Skill: {bot_profile['skill']}")
