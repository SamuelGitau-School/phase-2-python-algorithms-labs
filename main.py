# Import functions from your custom module file
from tracker_modules import (
    create_savings_goal, 
    update_savings_progress, 
    send_goal_notification
)

def main():
    print("Welcome to the Savings Goal Tracking System")
    
    # 1. Gather requirements/input to create goal
    current_user = create_savings_goal()
    
    # 2. Process updates
    update_savings_progress(current_user)
    
    # 3. Output statuses and notifications
    send_goal_notification(current_user)

# Ensures main() only runs if this file is executed directly
if __name__ == "__main__":
    main()