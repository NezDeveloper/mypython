# 2. Function มี parameter และไม่มี return
# มี parameter คือมีอะไรในวงเล็บหลังชื่อฟังก์ชั่น
# parameter ถือว่าเป็นตัวแปรประเภทหนึ่ง แต่ว่าจะใช้ได้เฉพาะฟังก์ชั่นนั้นเท่านั้น
# ไม่มี return คือ ไม่มีคำสั่ง return ในตัวฟังก์ชั่น

def sumNumber(aa, bb) : #อย่าลืม colon
    print(f'ผลรวมของ {aa} และ {bb} เท่ากับ {aa + bb}')
    print('ok นะ จ๊ะ')

def avarageNumber(n1, n2, n3, n4) : #อย่าลืม colon
    print(f'ค่าเฉลี่ยของเลข {n1,} {n2}, {n3}, {n4} คือ {(n1 + n2 + n3 + n4) / 4}')
    print('เข้าใจตรงกัน...')

sumNumber(10, 70 ) #ข้อมูลที่ส่งให้ parameter เรียก Arguement
sumNumber(111, 222 )
print('...................................')

avarageNumber(10, 20, 32, 10)
print('...................................')
print('     ^_^')