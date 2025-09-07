# เขียนโปรแกรมคำนวณพื้นที่วงกลม และเส้นรอบวงกลม โดยรับค่ารัศมีทางแป้นพิมพ์ แล้วแสดงผลพื้นที่และเส้นรอบวงกลมที่คำนวณได้ทางหน้าจอ
# 1. รับค่ารัศมี 
# 2. คำนวณพื้นที่ (3.1416 * radius * radius)
# 3. คำนวณเส้นรอบวงกลม (2* 3.1416 * radius)
# 3. แสดงผลพื้นที่ และเส้นรอบ
# 4. แสดงชื่อโปรแกรม


def showProgramName() :
    print('+++++++++++++++++++++++++')
    print('  Calculator of Circle   ')
    print('+++++++++++++++++++++++++')

def inputRadius() :
    radius = float( input('ป้อนรัศมี :') )
    return radius

def calArea( r ) :
    return 3.1416 * r * r

def calLine ( r ) :
    return 2 * 3.1416 * r

def showAreaAndLine(area, line) :
    print(f'พื้นที่วงกลม : {area:,.2f} ')
    print(f'เส้นรอบวงกลม : {line:,.2f} ')

showProgramName()
radius1 = inputRadius()
print('+++++++++++++++++++++++++')
area = calArea(radius1)
line = calLine(radius1)
showAreaAndLine(area, line)
print('+++++++++++++++++++++++++')