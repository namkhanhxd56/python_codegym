from datetime import datetime
name = "Alice"
age = 25
height = 1.68
is_student = True
print("Tên:", name)
print("Tuổi:", age)
print("Chiều cao:", height)
print("Là sinh viên:", is_student)
this_year = datetime.today().year
year_of_birth = this_year - age
print("năm sinh:",year_of_birth)
age = age + 1
print("Tuổi sau một năm:", age)
