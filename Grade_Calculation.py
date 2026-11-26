
Maths=50
English=60
Physics=65
Chemistry=80
Malayalam=90


average=(Maths+English+Physics+Chemistry+Malayalam)/5

print(f'Average mark : {average}')

if average>=90 and average<100 :
    print('You have A Grade')
elif average>=80 :
    print('You Have B Grade')
elif average>=70:
    print('You have C Grade')
elif average>=60:
    print('You have D Grade')
elif average>=50:
    print('You have E Grade')
else:
    print('F Grade')

if average<40:
    print('You Failed')

if Maths<40 or English<40 or Physics<40 or Chemistry<40 or Malayalam<40 :
    print('You should score atleast 40 in a subject')
else :
    print('You obtained more than 40 ')

day1=True
day2=True
day3=False
day4=True
if day1==True and day2==True and day3==True and day4 ==True :
    print('You have absent')
else:
    print('Valid Score')
