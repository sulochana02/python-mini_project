
# 1.Employee Management System

# List to store all employees
employees = []

# Function to add a new employee
def add_employee():
    name = input("Enter employee name: ")
    age = input("Enter employee age: ")
    role = input("Enter employee role: ")
    salary = input("Enter employee salary: ")

    employee = {
        "name": name,
        "age": age,
        "role": role,
        "salary": salary
    }
    employees.append(employee)
    print(f"{name} added successfully!\n")

# Function to update an employee
def update_employee():
    name = input("Enter the name of the employee to update: ")
    for emp in employees:
        if emp["name"].lower() == name.lower():
            emp["age"] = input(f"Enter new age (current: {emp['age']}): ") or emp["age"]
            emp["role"] = input(f"Enter new role (current: {emp['role']}): ") or emp["role"]
            emp["salary"] = input(f"Enter new salary (current: {emp['salary']}): ") or emp["salary"]
            print(f"{name}'s details updated successfully!\n")
            return
    print(f"Employee named {name} not found.\n")

# Function to delete an employee
def delete_employee():
    name = input("Enter the name of the employee to delete: ")
    for emp in employees:
        if emp["name"].lower() == name.lower():
            employees.remove(emp)
            print(f"{name} deleted successfully!\n")
            return
    print(f"Employee named {name} not found.\n")

# Function to display all employees
def display_employees():
    if not employees:
        print("No employees found.\n")
        return
    print("\nList of Employees:")
    for emp in employees:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Role: {emp['role']}, Salary: {emp['salary']}")
    print()

# Main program loop
def main():
    while True:
        print("=== Employee Management System ===")
        print("1. Add Employee")
        print("2. Update Employee")
        print("3. Delete Employee")
        print("4. Display Employees")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            update_employee()
        elif choice == "3":
            delete_employee()
        elif choice == "4":
            display_employees()
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

# Run the program
if __name__ == "__main__":
    main()


#MINI PROJECT2 STUDENT REPORT CARD

    # Function to calculate total and average
def calculate_total_and_average(marks):
    total = sum(marks.values())
    average = total / len(marks)
    return total, average

# Function to determine grade based on average
def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

# Function to print the formatted report card
def print_report_card(student):
    print("\n--- STUDENT REPORT CARD ---")
    print(f"Name: {student['name']}")
    print("----------------------------")
    for subject, mark in student['marks'].items():
        print(f"{subject}: {mark}")
    total, average = calculate_total_and_average(student['marks'])
    grade = get_grade(average)
    print("----------------------------")
    print(f"Total Marks: {total}")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")
    print("----------------------------\n")

# Main Program
student = {
    "name": input("Enter student name: "),
    "marks": {
        "Math": int(input("Enter Math marks: ")),
        "Science": int(input("Enter Science marks: ")),
        "English": int(input("Enter English marks: "))
    }
}

print_report_card(student)


#MINI PROJECT3 SHOPPING CART SYSTEM

# Mini Project 3: Shopping Cart System

# Initialize an empty cart (list of dictionaries)
cart = []

def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter product quantity: "))
    
    # Create a dictionary for the product
    product = {"name": name, "price": price, "quantity": quantity}
    
    # Add product to cart
    cart.append(product)
    print(f"{name} has been added to the cart.\n")

def remove_product():
    if not cart:
        print("Cart is empty! Nothing to remove.\n")
        return
    name = input("Enter the product name to remove: ")
    for item in cart:
        if item["name"].lower() == name.lower():
            cart.remove(item)
            print(f"{name} has been removed from the cart.\n")
            return
    print(f"{name} not found in the cart.\n")

def display_cart():
    if not cart:
        print("Cart is empty!\n")
        return
    print("\nYour Cart:")
    print("{:<20} {:<10} {:<10} {:<10}".format("Product", "Price", "Quantity", "Total"))
    print("-"*55)
    total_bill = 0
    for item in cart:
        total = item["price"] * item["quantity"]
        total_bill += total
        print("{:<20} {:<10.2f} {:<10} {:<10.2f}".format(item["name"], item["price"], item["quantity"], total))
    print("-"*55)
    print(f"Total Bill: {total_bill:.2f}\n")

def main():
    while True:
        print("===== Shopping Cart Menu =====")
        print("1. Add Product")
        print("2. Remove Product")
        print("3. View Cart")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            add_product()
        elif choice == "2":
            remove_product()
        elif choice == "3":
            display_cart()
        elif choice == "4":
            print("Thank you for shopping with us!")
            break
        else:
            print("Invalid choice! Please try again.\n")

# Run the program
main()


 # Mini Project 4: Login & User Validation

# Step 1: Store users in a dictionary (username: password)
users = {
    "harini": "harini123",
    "aishu": "aishu456",
    "rikvi": "rikvi789"
}

# Step 2: Take login input
username = input("Enter your username: ")
password = input("Enter your password: ")

# Step 3: Validate credentials
if username in users:  # Check if username exists
    if users[username] == password:  # Check if password matches
        print(f"Login successful! Welcome, {username}.")
    else:
        print("Login failed: Incorrect password.")
else:
    print("Login failed: Username not found.")



   #  MINI PROJECT 5 Unique Visitor Counter

# Step 1: Create a set to store visitor names
unique_visitors = set()

# Step 2: Add visitor names
while True:
    name = input("Enter visitor name (or type 'exit' to stop): ")
    if name.lower() == 'exit':
        break
    unique_visitors.add(name)  # Sets automatically avoid duplicates

# Step 3: Print total unique visitors
print(f"Total unique visitors: {len(unique_visitors)}")
print("Visitor list:", unique_visitors) 



# Mini Project 6: String Formatter Tool

# Step 1: Take user input
name = input("Enter your name: ")
product = input("Enter product name: ")

# Step 2: Display a formatted sentence
formatted_sentence = f"Hello {name}, you have purchased {product}."
print("\nFormatted Sentence:")
print(formatted_sentence)

# Step 3: Show padded output
width = 50  # Total width for padding
print("\nPadded Outputs:")
print("Left aligned:   ", formatted_sentence.ljust(width))
print("Right aligned:  ", formatted_sentence.rjust(width))
print("Center aligned: ", formatted_sentence.center(width))


# MINI PROJECT 7 Bank Account System

# Step 1: Create a dictionary to store account details
account = {}

# Function to create account
def create_account():
    name = input("Enter your name: ")
    balance = float(input("Enter initial balance: "))
    account["name"] = name
    account["balance"] = balance
    print("Account created successfully!\n")

# Function to deposit money
def deposit():
    amount = float(input("Enter amount to deposit: "))
    account["balance"] += amount
    print(f"Deposited {amount}. New balance: {account['balance']}\n")

# Function to withdraw money
def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    if amount <= account["balance"]:
        account["balance"] -= amount
        print(f"Withdrawn {amount}. New balance: {account['balance']}\n")
    else:
        print("Insufficient balance!\n")

# Function to check balance
def check_balance():
    print(f"Account Holder: {account['name']}")
    print(f"Current Balance: {account['balance']}\n")

# Main program
create_account()

while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        deposit()
    elif choice == "2":
        withdraw()
    elif choice == "3":
        check_balance()
    elif choice == "4":
        print("Thank you for using the bank system!")
        break
    else:
        print("Invalid choice! Try again.\n")


# Mini Project 8: Voting System

# Step 1: Store candidates and votes
votes = {
    "Harini": 0,
    "Aishu": 0,
    "Rikvi": 0
}

# Step 2: Voting process
while True:
    print("\nCandidates:", list(votes.keys()))
    choice = input("Enter your vote (or type 'exit' to finish): ")

    if choice.lower() == "exit":
        break
    elif choice in votes:
        votes[choice] += 1
        print("Vote added!")
    else:
        print("Invalid candidate!")

# Step 3: Display results
print("\nVoting Results:")
for candidate, count in votes.items():
    print(f"{candidate}: {count} votes")

# Step 4: Find winner
winner = max(votes, key=votes.get)
print(f"\nWinner is: {winner}")


 #  MINI PROJECT 9 Course Enrollment System

# Step 1: Dictionary to store students and their courses
students = {}

# Function to add student
def add_student():
    name = input("Enter student name: ")
    courses = input("Enter courses (comma separated): ").split(",")
    students[name] = [course.strip() for course in courses]
    print("Student added successfully!\n")

# Function to update courses
def update_courses():
    name = input("Enter student name to update: ")
    if name in students:
        courses = input("Enter new courses (comma separated): ").split(",")
        students[name] = [course.strip() for course in courses]
        print("Courses updated!\n")
    else:
        print("Student not found!\n")

# Function to display student details
def display_students():
    if not students:
        print("No students found.\n")
    else:
        print("\nStudent Details:")
        for name, courses in students.items():
            print(f"{name}: {courses}")
        print()

# Main menu
while True:
    print("1. Add Student")
    print("2. Update Courses")
    print("3. Display Students")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        update_courses()
    elif choice == "3":
        display_students()
    elif choice == "4":
        print("Exiting system...")
        break
    else:
        print("Invalid choice!\n")


 #  MINI PROJECT 10 Number Utility Tool

# Function to convert number
def convert_number(num):
    print("\nConversions:")
    print("Binary:", bin(num))
    print("Octal:", oct(num))
    print("Hexadecimal:", hex(num))

# Function to format number with commas
def format_number(num):
    print("\nFormatted Number with commas:")
    print(f"{num:,}")

# Function to show scientific notation
def scientific_notation(num):
    print("\nScientific Notation:")
    print(f"{num:.2e}")

# Main program
num = int(input("Enter a number: "))

convert_number(num)
format_number(num)
scientific_notation(num)

