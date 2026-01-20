class College:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, name, roll_no, department, email):
        student = {
            "name": name,
            "roll_no": roll_no,
            "department": department,
            "email": email
        }
        self.students.append(student)

    def display_students(self):
        if not self.students:
            print("No student records available.")
            return

        print(f"Student Records - {self.name}")
        for i, s in enumerate(self.students, start=1):
            print(
                f"{i}. Name: {s['name']}, Roll No: {s['roll_no']}, "
                f"Department: {s['department']}, Email: {s['email']}"
            )


# 🔹 Login-related code (ADD / MODIFY HERE)
def login(username, password):
    if username == "admin" and password == "admin123":
        print("Login successful")
    else:
        print("Invalid credentials")


# 🔹 Main execution
if __name__ == "__main__":
    college = College("ABC College")

    college.add_student("Rahul", 101, "Computer Science", "rahul@gmail.com")
    college.add_student("Priya", 102, "Electronics", "priya@gmail.com")

    college.display_students()

    # Calling login function (optional)
    login("admin", "admin123")
