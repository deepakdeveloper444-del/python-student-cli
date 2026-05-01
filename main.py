class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}")


students = []



while True:
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    
    s = Student(name, marks)

    
    students.append(s)

    choice = input("Do you want to add another student? (y/n): ")
    if choice.lower() == 'n':
        break



print("\n--- Student List ---")
for s in students:
    s.display()



total = 0
for s in students:
    total += s.marks

if len(students) > 0:
    avg = total / len(students)
    print(f"\nAverage Marks: {avg}")



top_student = students[0]

for s in students:
    if s.marks > top_student.marks:
        top_student = s

print(f"\nTop Student: {top_student.name} with {top_student.marks} marks")



search_name = input("\nEnter name to search: ")
found = False

for s in students:
    if s.name.lower() == search_name.lower():
        print("Student Found:")
        s.display()
        found = True
        break

if not found:
    print("Student not found")
