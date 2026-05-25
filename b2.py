std_name = ' nguYEn vAn a '
course_code = 'PYTHON-01'
price_course = '15000000'
status = 'paid'

new_std_name = std_name.title().strip()
new_cs_code = course_code.strip()
new_price = price_course.strip()
new_status = status.strip()

print(f'Hoc vien: {new_std_name}')
print(f'Ma mon hoc: {new_cs_code}')
print(f'So tien: {new_price}')
print(f'Trang thai: {new_status}')

transaction = 'Nguyen Van A, PYTHON-001, 15000000, paid'
new_transaction = transaction.split('|')
print(new_transaction)

