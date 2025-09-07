def showProgramName() :
    print('+++++++++++++++++++++++++')
    print('  Calculator of Circle   ')
    print('+++++++++++++++++++++++++')

def inputr() :
    r = float( input('ป้อนรัศมี :') )
    return r

def one( r ) :
    return 3.1416 * r * r

def two( r ) :
    return 2 * 3.1416 * r

def showOneAndTwo() :
    r = inputr()
    print(f'วงกลม : {3.1416 * r * one:,.2f}')
    print(f'เส้นวงกลม : {2 * 3.1416 * two:,.2f}')

showProgramName()
showOneAndTwo()