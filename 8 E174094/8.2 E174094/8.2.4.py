# Prompt the user to input the name of the student
name = input("Enter the name of the student: ")

# Prompt the user to input marks for 3 subjects
subject1 = float(input("Enter marks for subject 1: "))
subject2 = float(input("Enter marks for subject 2: "))
subject3 = float(input("Enter marks for subject 3: "))

# Calculate the total marks
total_marks = subject1 + subject2 + subject3

# Calculate the average marks
average_marks = total_marks / 3

# Print the name, total marks, and average marks
print("Student Name:", name)
print("Total marks:", total_marks)
print("Average marks:", average_marks)
