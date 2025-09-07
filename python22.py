# break และ Continue ใน Loop
# Break ใน Loop ทำงานเมื่อไหร่ ให้หยุดการทำงานใน Loop ทันที
# Continue ใน Loop ทำงานเมื่อไหร่ ถือว่าจบรอบนั้นทันทีและให้วนทำงานในรอบถัดไป

for a in range(10) :
    print(f'{a+1} Hi....')
    if a == 3 :
        # break
        continue
    print(f'{a+1} Hello....')