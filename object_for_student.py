## the actual identity of what is described in class

from class_for_student import Student

name = input('Enter student name: ')
major = input('Enter student major: ')
cgp = float(input('Enter student cgp: '))
if cgp <= 1.5:
  is_on_probation = True
else:
  is_on_probation = False

student = Student(name, major, cgp, is_on_probation)
print('\n---STUDENT INFORMATION---')
print(f'Name: {student.name}')
print(f'Major: {student.major}')
print(f'CGPA: {student.cgp}')
print(f'On Probation: {student.is_on_probation}')


student1 = Student('louis Paul', 'python(AI Engineering)', 4.9 , False)
print(student1)
student2 = Student('peter', 'accounting', 4.7 , False)
print(student2)
