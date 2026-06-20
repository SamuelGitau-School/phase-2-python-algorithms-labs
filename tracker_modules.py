import json
from datetime import datetime

DB_FILE = "database.json"

def load_data():
    """Helper to Retrieve all database records"""
    try:
        with open(DB_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_data(data):
    """Helper to Store data back into the JSON file"""
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=4)

def create_savings_goal():
    print("\n--- Create a New Goal ---")
    user_id = input("Enter User ID: ")
    target_amount = float(input("Enter Target Savings Amount: $"))
    target_date = input("Enter Target Date (YYYY-MM-DD): ")
    
    # Structure the data payload
    data = load_data()
    data[user_id] = {
        "TargetAmount": target_amount,
        "TargetDate": target_date,
        "AmountSaved": 0.0
    }
    
    save_data(data)
    print(f"Savings goal for {user_id} successfully created!")
    return user_id

def update_savings_progress(user_id):
    print("\n--- Update Savings Progress ---")
    data = load_data()
    
    if user_id not in data:
        print("Error: User ID not found.")
        return

    deposit_amount = float(input("Enter amount to deposit into savings: $"))
    
    # Update logic
    data[user_id]["AmountSaved"] += deposit_amount
    save_data(data)
    
    print(f"Progress updated. Total saved: ${data[user_id]['AmountSaved']:.2f}")

def check_goal_status(user_id):
    data = load_data()
    if user_id not in data:
        return "User not found"
        
    user_goal = data[user_id]
    current_date = datetime.now().date()
    target_date = datetime.strptime(user_goal["TargetDate"], "%Y-%m-%d").date()
    
    if user_goal["AmountSaved"] >= user_goal["TargetAmount"]:
        return "Goal Achieved"
    elif current_date > target_date and user_goal["AmountSaved"] < user_goal["TargetAmount"]:
        return "Overdue"
    else:
        return "In Progress"

def send_goal_notification(user_id):
    print("\n--- Notification Center ---")
    data = load_data()
    status = check_goal_status(user_id)
    user_goal = data[user_id]
    
    # Compose and Send (Print) messages
    if status == "Goal Achieved":
        print(f"[NOTIFICATION] Congratulations {user_id}! You have reached your target of ${user_goal['TargetAmount']}!")
    elif status == "Overdue":
        print(f"[NOTIFICATION] Alert: Your target date ({user_goal['TargetDate']}) has passed. Keep pushing!")
    else:
        remaining = user_goal["TargetAmount"] - user_goal["AmountSaved"]
        print(f"[NOTIFICATION] Keep going! Saved: ${user_goal['AmountSaved']}. Only ${remaining:.2f} left to go.")