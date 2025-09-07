def dot() :
    print('????????????????????????????????')

def header() :
    dot()
    print('     สวัสดีจ้า มาคำนวณกันเถอะ     ')

def showHeader() :
    print('          CALCULATOR         ')
    dot()

def showMenuAndSelect() :
    print('1. บวก')
    print('2. ลบ')
    print('3. คูณ')
    print('4. หาร')
    menu = int(input('ป้อนเมนูที่ต้องการคำนวณ : '))
    return menu

def calculator() :
    menu = showMenuAndSelect()
    num1 = float(input('ป้อนตัวเลขที่ 1 :'))
    num2 = float(input('ป้อนตัวเลขที่ 2 :'))
    if menu == 1 :
        print(f'{num1} + {num2} = {num1 + num2} ')
    elif menu == 2 :
        print(f'{num1} - {num2} = {num1 - num2} ')
    elif menu == 3 :
        print(f'{num1} * {num2} = {num1 * num2} ')
    elif menu == 4 :
        print(f'{num1} / {num2} = {num1 / num2} ')
    else : 
        print('คุณเลือกเมนูไม่ถูกต้อง')
    dot()

header()
showHeader()
calculator()