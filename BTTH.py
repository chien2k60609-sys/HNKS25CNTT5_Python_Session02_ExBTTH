name = input('Nhập họ và tên bệnh nhân: ')
year_of_birth = int(input('Nhập năm sinh bệnh nhân: '))
days_sick = int(input('Nhập số ngày bị bệnh: '))
body_temperature = float(input('Nhập nhiệt độ cơ thể (°C): '))
examination_fee = float(input('Nhập chi phí khám: '))

if name.strip() == '' or year_of_birth < 1900 or year_of_birth > 2024 or days_sick < 0 or body_temperature < 30 or body_temperature > 45 or examination_fee <= 0:
    print('Dữ liệu nhập vào không hợp lệ. Vui lòng kiểm tra lại thông tin và thử lại.')
else:
    current_year = 2024
    patient_age = current_year - year_of_birth
    surcharge = 0.1 * examination_fee
    total_cost = examination_fee + surcharge

    print(f'Tuổi bệnh nhân: {patient_age} tuổi')
    print(f'Phụ phí: {surcharge:.2f} VNĐ')
    print(f'Tổng chi phí: {total_cost:.2f} VNĐ')

if body_temperature > 38 and days_sick > 3:
    health_status = 'Nguy hiểm'
elif body_temperature > 38:
    health_status = 'Sốt cao'
elif body_temperature > 37.5:
    health_status = 'Sốt nhẹ'
else:
    health_status = 'Bình thường'
print(f'Tình trạng sức khỏe: {health_status}')

cost_level = "Cao" if total_cost > 500000 else "Thấp"
print(f'Mức chi phí: {cost_level}')
if health_status == 'Nguy hiểm':
    if patient_age > 60:
        priority = 'Cấp cứu'
    else:
        priority = 'Ưu tiên cao'
else:
    priority = 'Bình thường'
print(f'Mức độ ưu tiên: {priority}')

print('--- KẾT QUẢ ---')
print(f'Tên: {name}')
print(f'Tuổi: {patient_age}')
print(f'Nhiệt độ: {body_temperature} C')
print(f'Số ngày bệnh: {days_sick}')
print(f'Tình trạng: {health_status}')
print(f'Mức độ ưu tiên: {priority}')
print(f'Tổng chi phí: {total_cost:.2f} VND')
print(f'Mức chi phí: {cost_level}')