# wallet_balance = 1500
# item_price = 2000

# if wallet_balance >= item_price:
#     new_balance = wallet_balance - item_price
#     print(f"Purchase successful, your new balance is: {new_balance}")
# else:
#     print(f"Insufficient balance. you need {item_price - wallet_balance} more to make this purchase.")

# minimum_age = 18
# user_age = 20

# if user_age >= minimum_age:
#     print(f"Access granted. You are allowed to book a riding service.")
# else:
#     print(f"Access denied. You must be at least {minimum_age} years old to book a riding service.")

# user_role = "guest"

# if user_role == "admin":
#     print(f"Access granted, you can view, edit or delete all the records.")
# elif user_role == "editor":
#     print(f"Access granted, you can view and edit the records.")
# elif user_role == "viewer":
#     print(f"Access granted, you can only view the records.")
# else:
#     print(f"Access denied, you do not have the permissions to access the records, Please login with a valid account.")

# # Create a variable named cart_total and set it to 750.
# # Write an if / elif / else structure to determine the shipping_cost:
# # If cart_total is 1000 or more, the shipping is free (0).
# # Else if (elif) cart_total is 500 or more (but less than 1000), the shipping is 150.
# # Else (for anything under 500), the shipping is 300.
# # Store the result in a new variable called shipping_cost.
# # Print an f-string that says: "Your cart total is {cart_total} PKR. Your shipping cost is {shipping_cost} PKR."

# cart_total = 750
# shipping_cost = 0

# if cart_total >= 1000:
#     shipping_cost = 0
# elif cart_total >= 500:
#     shipping_cost = 150
# else:
#     shipping_cost = 300

# print(f"Your cart total is {cart_total} PKR. Your shipping cost is {shipping_cost} PKR.")

# user_names = ["Ali", "Usman", "Sara"]

# for name in user_names:
#     if name == "Ali":
#         print(f"Hello {name}, welcome back!")
#     elif name == "Usman":
#         print(f"Hello {name}, how have you been?")
#     elif name == "Sara":
#         print(f"Hello {name}, it's great to see you!")
#     else:
#         print(f"Hello {name}, welcome!")

# user_age = [15, 22, 17, 30, 12, 19]
# for age in user_age:
#     if age >= 18:
#         print(f"User aged {age} is an Adult.")
#     else:
#         print(f"User aged {age} is a Minor.")


# product = {
#     "name" : "Mechanical Keyboard",
#     "price": 3500,
#     "inStock": True 
# }

# print(f"Product Name: {product['name']}.")
# print(f"Product Price: {product['price']} PKR.")
# print(f"Product availability: {'In Stock' if product['inStock'] else 'Out of Stock'}.")

# # Create a dictionary named user_profile.
# # Give it exactly these four keys and values:
# # "username" with the value "ali_dev"
# # "role" with the value "editor"
# # "login_count" with the value 5
# # "is_active" with the value True
# # Write an f-string that prints: "User ali_dev is an editor and has logged in 5 times." (Hint: Use the dictionary keys to pull the data dynamically, don't just type the words!)
# # Finally, simulate the user logging in again by updating the "login_count" to 6, and print the new count.

# user_profile = {
#     "user_name" : "ali_dev",
#     "role": "editor",
#     "login_count": 5,
#     "is_active": True
# }

# print(f"User {user_profile['user_name']} is an {user_profile['role']} and has logged in {user_profile['login_count']} times.")

# user_profile["login_count"] += 1
# print(f"User {user_profile['user_name']} is a {user_profile['role']} and has logged in {user_profile['login_count']} times.")

# employees = [
#     {"name": "Usman", "age": 22, "designation": "AI-Ingineer"},
#     {"name": "Sarah", "age": 20, "designation": "Software Engineer"}
# ]

# for emp in employees:
#     print(f"Employee Name: {emp['name']}, is {emp['age']} years old and works as a {emp['designation']} at Folio 3.")

# Create a list named cart_items containing exactly 3 dictionaries.
# Each dictionary must have two keys: "item_name" (a string) and "price" (a number).
# Make sure at least one item is over 1000 PKR, and at least one is under 1000 PKR.
# Write a for loop to iterate through cart_items. Let's call our temporary variable item.
# Inside the loop, write an if/else statement checking the price:
# If the price is 1000 or more, print an f-string: "{item_name} is a PREMIUM item."
# Else, print an f-string: "{item_name} is a STANDARD item."
# (Hint: Remember to use the item dictionary to pull out the item_name and price dynamically!)

# cart_items = [
#     {"item_name": "Chicken Tikka", "price": 1200},
#     {"item_name": "Beef Burger", "price": 800},
#     {"item_name": "Coffee Mug", "price": 500}
# ]
# for item in cart_items:
#     if item['price'] >= 1000:
#         print(f"{item['item_name']} is a premium item.")
#     else:
#         print(f"{item['item_name']} is a standard item.")

# def calculate_discounted_price(original_price, discount_percentage):
#     discounted_amount = original_price * (discount_percentage / 100)
#     actual_amount = original_price - discounted_amount
#     return actual_amount

# final_price_1 = calculate_discounted_price(2000, 20)

# print(f"The amount that you are supposed to pay after {20}% discount is : {final_price_1} PKR.")

# Define a function named check_voting_eligibility.
# It should take one parameter: age.
# Inside the function, write an if/else statement:
# If age is 18 or older, return the string "Eligible to vote".
# Else, return the string "Not eligible to vote".
# Below the function, create a list of ages: [16, 18, 21, 15, 30].
# Write a for loop to go through the list of ages.
# Inside the loop, call your function, passing in the current age. Store the returned result in a variable called status.
# Print an f-string: "Age {age}: {status}"

# def check_voting_eligibility(age):
#     if age >= 18:
#         return "You are eligible to vote."
#     else:
#         return "You are not eligible to vote."

# ages = [16, 18, 21, 15, 30]

# for age in ages:
#     status = check_voting_eligibility(age)
#     print(f"You are {age} years old, so you are {status}")

# Define a function named check_driving_eligibility.
# The function should take one parameter: age.
# Inside the function, write an if/else statement:
# If age is 18 or older, return "Eligible to drive".
# Otherwise, return "Not eligible to drive".
# Below the function, create a list of ages: [14, 19, 17, 25, 16].
# Write a for loop to go through the list.
# Inside the loop:
# Call your function, passing the current age.
# Store the returned result in a variable called status.
# Print an f-string in this format:
# python
# Age {age}: {status}

# def check_driving_eligibility(age):
#     if age >= 18:
#         return "Eligible to drive"
#     else:
#         return "Not eligible to drive"

# ages = [14, 19, 17, 25, 16]

# for age in ages:
#     status = check_driving_eligibility(age)
#     print(f"Age {age}: {status}")

# Define a function named calculate_ticket_price.
# The function should take one parameter: age.
# Inside the function, use if/elif/else statements:
# If the age is below 5, return "Free Entry".
# If the age is between 5 and 17 (inclusive), return "Ticket Price: Rs. 300".
# If the age is between 18 and 59 (inclusive), return "Ticket Price: Rs. 600".
# Otherwise (age 60 or above), return "Ticket Price: Rs. 250".
# Below the function, create a list of ages:
# python
# ages = [3, 10, 18, 25, 62, 45, 7, 70]
# Write a for loop to iterate through the list.
# Inside the loop:
# Call your function using the current age.
# Store the returned result in a variable named status.
# Print the result using an f-string in this format:
# python
# Age {age}: {status}

# def calculate_ticket_price(age):
#     if age < 5:
#         return "Free Entry"
#     elif 5 <= age <= 17:
#         return "Ticket Price: Rs. 300"
#     elif 18 <= age <= 59:
#         return "Ticket Price: Rs. 600"
#     else:
#         return "Ticket Price: Rs. 250"

# ages = [3, 10, 18, 25, 62, 45, 7, 70]

# for age in ages:
#     status = calculate_ticket_price(age)
#     print(f"Age: {age}: {status}")

# userdata = {"name" : "Sarah", "age" : "21"}

# try:
#     user_role = userdata["role"]
#     print(f"User role : {user_role}")
# except KeyError:
#     print(f"User role is not defined in the dictionary or the database so we cannot retrieve the user_role")

# print("The application is still running despite the error.")

# Define a function named get_user_age that takes one parameter: user_data (a dictionary).
# Inside the function, write a try block:
# Try to access user_data["age"].
# If it works, return the age.
# Write an except KeyError block:
# If the key is missing, return the string "Age not provided".
# Below the function, create a list of two dictionaries:
# The first dictionary should have "name": "Sara" and "age": 25.
# The second dictionary should ONLY have "name": "Ahmed" (no age!).
# Write a for loop to iterate through the list.
# Inside the loop, call your get_user_age function, passing in the current dictionary. Store the result in a variable called age_status.
# Print an f-string: "User: {name}, Age Status: {age_status}" (Hint: You will need to pull the name out of the dictionary too!)

# def get_user_age(user_data):
#     try:
#         user_age = user_data["age"]
#         if(user_age):
#             return f"Age: {user_age}"
#     except KeyError:
#          return "The age is not provided."

# user_data = [
#     {"name" : "Sarah", "age": "21"},
#     {"name" : "Ahmed"}
    
# ]

# for employee in user_data:
#     age_status = get_user_age(employee)
#     print(f"User: {employee["name"]}, Age Status: {age_status}")

# import json

# python_user = {
#     "name" : "Usman",
#     "role": "admin",
#     "is_active": True
# }

# # I am converting this python dictionary into a json text
# json_string = json.dumps(python_user)
# print(json_string)

# # now i am converting this json text back to the python dictionary
# received_json = '{"name" : "Sarah", "age" : "25"}'
# python_dict = json.loads(received_json)
# print(python_dict["name"],python_dict["age"])

# Write a Python script that does the following:
# import json at the very top of your file.
# Create a variable named api_response that contains this exact JSON string:
# '{"status": "success", "data": {"user_id": 101, "credits": 50}}'
# (Notice it's a single string wrapped in single quotes, containing double quotes inside).
# Use json.loads() to convert api_response into a Python dictionary. Store it in a variable called parsed_data.
# Write an f-string that prints: "Status: {status}, User ID: {user_id}, Credits: {credits}" by extracting the values from parsed_data.
# (Hint: You will need to use nested dictionary keys like parsed_data['data']['user_id']).
# Finally, create a new Python dictionary named new_user with keys "name" and "is_verified" (set to True).
# Use json.dumps() to convert new_user into a JSON string and print it.

# import json

# api_response = '{"status": "success", "data": {"user_id": 101, "credits": 50}}'

# parsed_data = json.loads(api_response)
# print(f"Status: {parsed_data['status']}, User ID: {parsed_data['data']['user_id']}, Credits: {parsed_data['data']['credits']}")

# new_user = {"name" : "Sarah","is_active": True}
# json_string = json.dumps(new_user)
# print(json_string)

# import json

# api_response = '{"status": "completed", "order": {"order_id": 205, "total_amount": 1450}}'

# parsed_data = json.loads(api_response)

# print(
#     f"Status: {parsed_data['status']}, "
#     f"Order ID: {parsed_data['order']['order_id']}, "
#     f"Total: {parsed_data['order']['total_amount']} PKR"
# )

# new_product = {
#     "name": "Gaming Mouse",
#     "is_available": True
# }

# json_string = json.dumps(new_product)
# print(json_string)

# import json

# api_response = '{"status": "active", "account": {"account_id": 307, "balance": 2500}}'

# parsed_data = json.loads(api_response)

# print(
#     f"Status: {parsed_data['status']}, "
#     f"Account ID: {parsed_data['account']['account_id']}, "
#     f"Balance: {parsed_data['account']['balance']} PKR"
# )

# new_employee = {
#     "name": "Ahmed",
#     "is_verified": False
# }

# json_string = json.dumps(new_employee)
# print(json_string)

# import json

# api_response = '{"status": "delivered", "shipment": {"tracking_id": 8842, "distance": 320}}'

# parsed_data = json.loads(api_response)

# print(
#     f"Status: {parsed_data['status']}, "
#     f"Tracking ID: {parsed_data['shipment']['tracking_id']}, "
#     f"Distance: {parsed_data['shipment']['distance']} km"
# )

# new_driver = {
#     "name": "Bilal",
#     "is_available": True
# }

# json_string = json.dumps(new_driver)
# print(json_string)


# Program 1: Library Book Loans

# books = [
#     {"title": "The Hobbit", "copies": 2},
#     {"title": "Charlotte's Web", "copies": 1},
#     {"title": "Matilda", "copies": 0}
# ]

# borrow_requests = ["The Hobbit", "Matilda", "Unknown Book"]


# def borrow_book(book_title):
#     for book in books:
#         if book["title"] == book_title:
#             if book["copies"] > 0:
#                 book["copies"] -= 1
#                 return f"{book_title} borrowed successfully."
#             else:
#                 return f"{book_title} is currently unavailable."

#     return f"{book_title} was not found in the library."


# for requested_book in borrow_requests:
#     print(borrow_book(requested_book))

# print("\nBooks remaining:")
# for book in books:
#     print(f"{book['title']}: {book['copies']} copies")

# Program 2: Household Electricity Bills

# households = [
#     {"name": "Ali", "units_used": 85},
#     {"name": "Sara", "units_used": 240},
#     {"name": "Ahmed", "units_used": 410}
# ]


# def calculate_bill(units):
#     if units <= 100:
#         rate = 12
#     elif units <= 300:
#         rate = 18
#     else:
#         rate = 25

#     return units * rate


# for household in households:
#     bill = calculate_bill(household["units_used"])
#     print(
#         f"{household['name']} used {household['units_used']} units "
#         f"and owes Rs. {bill}."
#     )

# Program 3: IT Support Ticket Priorities

# support_tickets = [
#     {"ticket_id": 101, "customer": "Mina", "issue": "Cannot log in", "urgency": 9},
#     {"ticket_id": 102, "customer": "Omar", "issue": "Printer is slow", "urgency": 4},
#     {"ticket_id": 103, "customer": "Zara", "issue": "App keeps closing", "urgency": 7}
# ]


# def get_priority(urgency):
#     if urgency >= 8:
#         return "High"
#     elif urgency >= 5:
#         return "Medium"
#     else:
#         return "Low"


# high_priority_count = 0

# for ticket in support_tickets:
#     priority = get_priority(ticket["urgency"])

#     if priority == "High":
#         high_priority_count += 1

#     print(
#         f"Ticket {ticket['ticket_id']} for {ticket['customer']}: "
#         f"{ticket['issue']} - {priority} priority"
#     )

# print(f"High-priority tickets: {high_priority_count}")

# import json


# runner_response = (
#     '{"status": "success", "race": "Python Marathon Live", '
#     '"runners": ['
#     '{"name": "Usman", "bib": 101, "age": 22, "checked_in": false}, '
#     '{"name": "Sara", "bib": 102, "age": 16, "checked_in": false}, '
#     '{"name": "Ahmed", "bib": 103, "age": 31, "checked_in": true}'
#     ']}'
# )
# runner_data = json.loads(runner_response)


# def check_runner_category(age):
#     if age < 18:
#         return "Junior"
#     elif age <= 39:
#         return "Adult"
#     else:
#         return "Veteran"


# checked_in_count = 0

# print(f"{runner_data['race']} - Runner Check-in")

# for runner in runner_data["runners"]:
#     category = check_runner_category(runner["age"])

#     if runner["checked_in"]:
#         status = "Already checked in"
#         checked_in_count += 1
#     else:
#         runner["checked_in"] = True
#         status = "Checked in successfully"
#         checked_in_count += 1

#     print(
#         f"BIB {runner['bib']} - {runner['name']} "
#         f"({category}): {status}"
#     )

# print(f"Total runners checked in: {checked_in_count}")

# import json


# results_response = (
#     '{"status": "success", "race": "Python Marathon Live", '
#     '"results": ['
#     '{"name": "Usman", "finish_seconds": 2520}, '
#     '{"name": "Sara", "finish_seconds": 2880}, '
#     '{"name": "Ahmed", "finish_seconds": 2340}, '
#     '{"name": "Mina", "finish_seconds": 2700}'
#     ']}'
# )
# results_data = json.loads(results_response)


# def format_finish_time(total_seconds):
#     minutes = total_seconds // 60
#     seconds = total_seconds % 60
#     return f"{minutes}:{seconds:02d}"


# def get_performance_label(total_seconds):
#     if total_seconds < 2400:
#         return "Excellent"
#     elif total_seconds < 2700:
#         return "Good"
#     else:
#         return "Finished"


# ranked_results = sorted(
#     results_data["results"],
#     key=lambda result: result["finish_seconds"]
# )

# print(f"{results_data['race']} - Race Results")

# for position, result in enumerate(ranked_results, start=1):
#     finish_time = format_finish_time(result["finish_seconds"])
#     performance = get_performance_label(result["finish_seconds"])

#     print(
#         f"{position}. {result['name']} - {finish_time} "
#         f"({performance})"
#     )

# winner = ranked_results[0]
# print(
#     f"\nWinner: {winner['name']} "
#     f"with a time of {format_finish_time(winner['finish_seconds'])}"
# )

# import json


# volunteer_response = (
#     '{"status": "success", "race": "Python Marathon Live", '
#     '"shifts": ['
#     '{"name": "Registration Desk", "capacity": 2, "assigned": []}, '
#     '{"name": "Water Station", "capacity": 3, "assigned": []}, '
#     '{"name": "Finish Line", "capacity": 2, "assigned": []}'
#     '], '
#     '"requests": ['
#     '{"name": "Aisha", "preferred_shift": "Registration Desk"}, '
#     '{"name": "Bilal", "preferred_shift": "Water Station"}, '
#     '{"name": "Zara", "preferred_shift": "Finish Line"}, '
#     '{"name": "Omar", "preferred_shift": "Registration Desk"}, '
#     '{"name": "Hina", "preferred_shift": "Water Station"}, '
#     '{"name": "Daniyal", "preferred_shift": "Medical Desk"}'
#     ']}'
# )
# volunteer_data = json.loads(volunteer_response)


# def assign_volunteer(request):
#     for shift in volunteer_data["shifts"]:
#         if shift["name"] != request["preferred_shift"]:
#             continue

#         if len(shift["assigned"]) < shift["capacity"]:
#             shift["assigned"].append(request["name"])
#             return f"Assigned to {shift['name']}"

#         return f"{shift['name']} is full"

#     return "Preferred shift was not found"


# print(f"{volunteer_data['race']} - Volunteer Assignments")

# for request in volunteer_data["requests"]:
#     assignment_status = assign_volunteer(request)
#     print(f"{request['name']}: {assignment_status}")

# print("\nShift summary:")
# for shift in volunteer_data["shifts"]:
#     names = ", ".join(shift["assigned"]) if shift["assigned"] else "No volunteers"
#     print(
#         f"{shift['name']} "
#         f"({len(shift['assigned'])}/{shift['capacity']}): {names}"
#     )

# import json


# medical_response = (
#     '{"status": "success", "race": "Python Marathon Live", '
#     '"aid_stations": ['
#     '{"location": "Start Line", "capacity": 5, "occupied": 1}, '
#     '{"location": "Midpoint", "capacity": 4, "occupied": 4}, '
#     '{"location": "Finish Line", "capacity": 6, "occupied": 2}'
#     '], '
#     '"requests": ['
#     '{"runner": "Usman", "location": "Start Line", "problem": "Minor cramp"}, '
#     '{"runner": "Sara", "location": "Midpoint", "problem": "Dehydration"}, '
#     '{"runner": "Ahmed", "location": "Finish Line", "problem": "Ankle pain"}, '
#     '{"runner": "Mina", "location": "Midpoint", "problem": "Dizziness"}, '
#     '{"runner": "Bilal", "location": "Medical Tent", "problem": "Headache"}'
#     ']}'
# )
# medical_data = json.loads(medical_response)


# def get_assistance_status(request):
#     for station in medical_data["aid_stations"]:
#         if station["location"] != request["location"]:
#             continue

#         if station["occupied"] < station["capacity"]:
#             station["occupied"] += 1
#             return f"Admitted at {station['location']}"
#         else:
#             return f"{station['location']} is currently full"

#     return "Requested medical station was not found"


# print(f"{medical_data['race']} - Medical Assistance")

# for request in medical_data["requests"]:
#     status = get_assistance_status(request)
#     print(
#         f"{request['runner']} ({request['problem']}): "
#         f"{status}"
#     )

# print("\nAid station summary:")
# for station in medical_data["aid_stations"]:
#     available = station["capacity"] - station["occupied"]

#     print(
#         f"{station['location']} "
#         f"({station['occupied']}/{station['capacity']} occupied, "
#         f"{available} spaces available)"
#     )

def create_account(accounts):
    print("\nCreate a new account")

    username = input("Choose a username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    if username in accounts:
        print("This username already exists.")
        return

    pin = input("Choose a 4-digit PIN: ").strip()

    if len(pin) != 4 or not pin.isdigit():
        print("PIN must contain exactly four digits.")
        return

    accounts[username] = {
        "pin": pin,
        "balance": 0.0
    }

    print(f"Account created successfully for {username}.")


def login(accounts):
    username = input("Username: ").strip()

    if username not in accounts:
        print("Account not found.")
        return None

    for attempt in range(3):
        pin = input("PIN: ").strip()

        if pin == accounts[username]["pin"]:
            print(f"\nWelcome back, {username}!")
            return username

        remaining_attempts = 2 - attempt
        print(
            f"Incorrect PIN. "
            f"{remaining_attempts} attempt(s) remaining."
        )

    print("Account temporarily locked.")
    return None


def read_amount(prompt):
    try:
        amount = float(input(prompt))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return None

        return amount

    except ValueError:
        print("Please enter a valid number.")
        return None


def account_menu(accounts, username):
    while True:
        print("\n1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Log out")

        choice = input("Select an option: ").strip()

        if choice == "1":
            balance = accounts[username]["balance"]
            print(f"Current balance: Rs. {balance:,.2f}")

        elif choice == "2":
            amount = read_amount("Deposit amount: ")

            if amount is not None:
                accounts[username]["balance"] += amount
                print(f"Rs. {amount:,.2f} deposited successfully.")

        elif choice == "3":
            amount = read_amount("Withdrawal amount: ")

            if amount is not None:
                balance = accounts[username]["balance"]

                if amount <= balance:
                    accounts[username]["balance"] -= amount
                    print(f"Rs. {amount:,.2f} withdrawn successfully.")
                else:
                    print("Insufficient balance.")

        elif choice == "4":
            print("You have been logged out.")
            return

        else:
            print("Invalid option.")


def main():
    accounts = {
        "demo": {
            "pin": "1234",
            "balance": 5000.0
        }
    }

    print("=== Python Bank System ===")

    while True:
        print("\n1. Create account")
        print("2. Log in")
        print("3. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            create_account(accounts)

        elif choice == "2":
            username = login(accounts)

            if username is not None:
                account_menu(accounts, username)

        elif choice == "3":
            print("Thank you for using Python Bank.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()






    