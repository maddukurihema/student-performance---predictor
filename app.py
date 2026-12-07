
print("======================================")
print(" SMART STUDENT PERFORMANCE PREDICTOR")
print("======================================")

print("\nEnter Your Academic Details")

student_name = input("Enter your name: ")

study_hours = float(input("Daily study hours: "))

attendance = float(input("Attendance percentage: "))

previous_marks = float(input("Previous exam marks (out of 100): "))

assignments = float(input("Assignment completion percentage: "))


print("\n========== STUDENT REPORT ==========")

print("Student Name:", student_name)
print("Study Hours:", study_hours)
print("Attendance:", attendance, "%")
print("Previous Marks:", previous_marks)
print("Assignments Completed:", assignments, "%")
print("====================================")
