name=input('enter the name of student')
math=int(input('entr the  marks of student'))
english=int(input('enter the marks of english'))
social=int(input('enter the marks of social'))

total=math+english+social
percentage=total/100
print(name)
if percentage>90:
    print('a+')
elif percentage<90:
    print('a')
else:
    print("fail")