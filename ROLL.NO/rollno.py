
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    number = input("Enter student number: ")
    birthday = input("Enter birthday (DDMMYYYY): ")

    roll_no = number + birthday[:4]

    print("Roll Number:", roll_no)
