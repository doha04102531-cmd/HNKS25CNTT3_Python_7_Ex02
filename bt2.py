transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid"

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts [1].strip()
amount = parts [2].strip()
status = parts[3].upper().strip()

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {int(amount):,} VND")
print(f"Trạng thái: {status}")