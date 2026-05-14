print("=========== STUDENT PERCENTAGE CALCULATOR ===========")

name = input("Enter Student Name: ")

print("\nSelect Education Type")
print("1. SSLC")
print("2. Karnataka PUC")
print("3. CBSE SSLC")
print("4. CBSE PUC")
print("5. CBSE Degree")
print("6. ICSE SSLC")
print("7. ICSE PUC")
print("8. ICSE Degree")
print("9. General Degree")

choice = int(input("\nEnter choice (1-9): "))

# Total marks setup
if choice == 1:
    exam = "SSLC"
    total_marks = 625
    
elif choice == 2:
    exam = "Karnataka PUC"
    total_marks = 600

elif choice == 3:
    exam = "CBSE SSLC"
    total_marks = 625
    
elif choice == 4:
    exam = "CBSE PUC"
    total_marks = 625
    
elif choice == 5:
    exam = "CBSE Degree"
    total_marks = 3000

elif choice == 6:
    exam = "ICSE SSLC"
    total_marks = 500

elif choice == 7:
    exam = "ICSE PUC"
    total_marks = 600

elif choice == 8:
    exam = "ICSE Degree"
    total_marks = 3000

elif choice == 9:
    exam = "General Degree"
    total_marks = 3000

else:
    print("Invalid Choice")
    exit()

# Input obtained marks
obtained_marks = float(input(f"\nEnter Obtained Marks out of {total_marks}: "))

# Percentage calculation
percentage = (obtained_marks / total_marks) * 100

# Grade calculation
if percentage >= 90:
    grade = "A+"
elif percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 35:
    grade = "Pass"
else:
    grade = "Fail"

# Display result
print("\n=============== RESULT ===============")
print("Student Name :", name)
print("Course Type  :", exam)
print("Total Marks  :", total_marks)
print("Obtained     :", obtained_marks)
print("Percentage   : {:.2f}%".format(percentage))
print("Grade        :", grade)
print("======================================")