# Day 2 Task: The Security Gate
# Goal: Check a list of users and print their access level.

users = ["Alice", "Admin", "Bob", "Charlie", "Admin", "Eve"]

# 1. Start a for loop to go through 'users'
for user in users:
    # 2. Check IF the user is "Admin"
    if user == "Admin":
        print(f"User {user}: ACCESS GRANTED (Admin)")
    # 3. Use ELIF to check IF the user is "Bob" (Special case!)
    elif user == "Bob":
        print(f"User {user}: ACCESS GRANTED (Special Guest)")
    # 4. Use ELSE for everyone else
    else:
        print(f"User {user}: ACCESS DENIED (Guest)")
