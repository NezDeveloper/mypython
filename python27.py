# 4. Function มี parameter และมี return

def calSqareArea(widths, longs) :
    return widths * longs

def funcInfo(id, name) :
    print('HI.......')
    return f'สวัสดี {id} คุณ {name}'

print(f'พท. กว้าง 20 ยาว 30 เท่ากับ {calSqareArea(20, 30)}')
print(f'พท. กว้าง 15 ยาว 200 เท่ากับ {calSqareArea(15, 200)}')

print(funcInfo('1234', 'สมชาย'))
print(funcInfo('5599', 'สมหญิง'))