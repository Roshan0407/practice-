name=input('enter the name of student')
science=int(input("enter the marks of science "))
computer=int(input('enter the marks of computer'))
math=int(input('enter the marks of maths '))
print(f' name of sutdent is {name}')
total=science+math+computer
percentage=(total/300)*100 
fail_count=0
if science<32:
    fail_count+=1
if math<32:
     fail_count+=1

if computer < 32:
     fail_count+=1
if fail_count==3:
    print(f'sorry {name} you fail in all subjects')

if fail_count>0:
    print(f'sorry {name} you  fail in {fail_count} subject')

else:
    total=science+math+computer
    percentage=(total/300)*100
    print(f'{name} has got  grade {percentage}')

    if percentage>=90:
        print('A+')
    elif percentage>=80:
        print('A')
    elif percentage>=70:
        print('B+')
    elif  percentage>=60:
        print('B')
    elif  percentage>=50:
        print('C+')
    elif  percentage>=40:
        print('C')
    elif  percentage>=32:
        print('D')
    else:
        print('Fail!  try  better in next exam')