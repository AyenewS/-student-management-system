def main(): 
    print("===== Student Management System =====") 
 
    # Ensure admin user exists 
    if not os.path.exists(USER_FILE): 
        print("No users found. Create an Admin account.") 
        uname = input("Set Admin Username: ") 
        pwd = getpass.getpass("Set Admin Password: ") 
        save_user(uname, pwd) 
        print("✅ Admin created! Please restart the program.") 
 
    username = None 
    while not username: 
        username = authenticate() 
 
    # Menu 
    while True: 
        print("\n--- Main Menu ---") 
        print("1. Add Student") 
        print("2. View All Students") 
        print("3. Search Student") 
        print("4. Update Student") 
        print("5. Delete Student") 
        print("6. Generate Report") 
        print("7. Logout & Exit") 
 
        choice = input("Enter choice: ") 
 
        if choice == "1": 
            add_student(username) 
        elif choice == "2": 
            view_students() 
        elif choice == "3": 
            search_student() 
        elif choice == "4": 
            update_student(username) 
        elif choice == "5": 
            delete_student(username) 
        elif choice == "6": 
            generate_report() 
        elif choice == "7": 
            log_activity(username, "Logged out") 
            print("👋 Goodbye!") 
            break 
        else: 
            print("❌ Invalid choice! Please try again.") 
 
if __name__ == "__main__": 
    main()