def dot() :
    print('^OO^  ^OO^  ^OO^  ^OO^  ^OO^')

def Header() :
    dot()
    print('^OO^ BMI CALCULATOR PROGRAM ^OO^')
    dot()

def inputyear() :
    n = input('ชื่อ-นามสกุล : ')
    y = int(input('ป้อนพ.ศ.เกิด : '))
    x = 2568 - y
    return n, y, x

def cal() :
    k = float(input('ป้อนน้ำหนัก (กิโลกรัม) : '))
    h = float(input('ป้อนส่วนสูง (เซนติเมตร) : '))
    bmi = (k /(( h / 100 ) ** 2))
    return k, h, bmi

def show() :
    n, y, x = inputyear()
    k, h, bmi = cal()
    print(f"คุณ{n} เกิดปี พ.ศ. {x} อายุ {y} ปี")
    print(f"น้ำหนัก {k} กิโลกรัม ส่วนสูง {h} เซนติเมตร")
    print(f"ค่า BMI ที่คำนวณได้ คือ {bmi:,.2f}")
    if bmi >= 40 :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักเกิน (อ้วนระดับรุนแรงมาก)")
    elif bmi >= 30 :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักเกิน (อ้วนมาก)")
    elif bmi >= 25 :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักเกิน (อ้วนระยะเริ่มต้น)")
    elif bmi >= 23 :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักเกิน (ท้วม)")
    elif bmi >= 18.5 :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักปกติ")
    else :
        print("แปลค่า BMI ที่คำนวณได้ คือ น้ำหนักน้อยไป")
    dot()

Header()
show()