# app.py (terminal frontend)
import backend


def ask_employee_details():
    name = input("Enter Name: ")
    birthdate = input("Enter Birthdate (DD-MM-YYYY): ")
    joining_date = input("Enter Joining Date (DD-MM-YYYY): ")
    skills = [s.strip() for s in input("Enter Skills (comma separated): ").split(",") if s.strip()]
    return name, birthdate, joining_date, skills


backend.load_data()

while True:
    print("\n--- Employee Directory ---")
    print("1. Add")
    print("2. View One")
    print("3. View All")
    print("4. Update")
    print("5. Delete")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = input("Enter Employee ID: ")
        name, birthdate, joining_date, skills = ask_employee_details()
        print(backend.add_employee(emp_id, name, birthdate, joining_date, skills)[1])

    elif choice == "2":
        emp = backend.get_employee(input("Enter Employee ID: "))
        if emp:
            name, dates, skills = emp
            print("Name:", name, "| Birthdate:", dates[0], "| Joining:", dates[1], "| Skills:", skills)
        else:
            print("Employee not found!")

    elif choice == "3":
        all_emp = backend.get_all_employees()
        if not all_emp:
            print("No employees yet.")
        for emp_id in all_emp:
            name, dates, skills = all_emp[emp_id]
            print(emp_id, "|", name, "|", dates, "|", skills)

    elif choice == "4":
        emp_id = input("Enter Employee ID to update: ")
        name, birthdate, joining_date, skills = ask_employee_details()
        print(backend.update_employee(emp_id, name, birthdate, joining_date, skills)[1])

    elif choice == "5":
        print(backend.delete_employee(input("Enter Employee ID to delete: "))[1])

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Wrong choice, try again.")