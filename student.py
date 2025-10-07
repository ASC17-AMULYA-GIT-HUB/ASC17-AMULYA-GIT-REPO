class Student:
    def __init__(self, student_id, student_name, city, marks1, marks2, marks3, fee_per_month, is_eligible_for_scholarship):
        self.student_id = student_id
        self.student_name = student_name
        self.city = city
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
        self.fee_per_month = fee_per_month
        self.is_eligible_for_scholarship = is_eligible_for_scholarship

    def get_annual_fee(self):
        return self.fee_per_month * 12

    def get_total_marks(self):
        return self.marks1 + self.marks2 + self.marks3

    def get_average(self):
        return self.get_total_marks() / 3

    def get_result(self):
        if self.marks1 > 60 and self.marks2 > 60 and self.marks3 > 60:
            return "pass"
        else:
            return "fail"


# Create students
student1 = Student(1, "Alice", "New York", 75, 80, 90, 500.0, True)
student2 = Student(2, "Bob", "Los Angeles", 55, 65, 70, 400.0, False)
student3 = Student(3, "Charlie", "Chicago", 85, 90, 95, 450.0, True)

students = [student1, student2, student3]

# Student with highest total marks
highest = max(students, key=lambda s: s.get_total_marks())
print(f"Highest total marks: {highest.student_name}")

# Student with lowest fee
lowest_fee = min(students, key=lambda s: s.fee_per_month)
print(f"Lowest fee: {lowest_fee.student_name}, Fee: {lowest_fee.fee_per_month}")

# Print each student's details
print("\nStudent details:")
for s in students:
    print(f"Name: {s.student_name}, Total: {s.get_total_marks()}, Average: {s.get_average():.2f}, Result: {s.get_result()}, Scholarship: {s.is_eligible_for_scholarship}")
