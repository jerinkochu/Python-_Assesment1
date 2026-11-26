def display_students(name,age,id,Department):

    print(f"Student Name : {name} | age : {age} | id : {id} | Department : {Department}")
def calculate_total(sub1,sub2,sub3,sub4,sub5):
    sum1=sub1+sub2+sub3+sub4+sub5
    print(F"Total Mark is : {sum1}")
    average= sum1/5
    print(f'Average is : {average}')
    return sum1
def calculate_average():
    pass
def calculate_grade(average):
    if average>=90:
        print('You have A Grade')
    elif average>=80:
        print('You have B grade')
    elif average>=70:
        print('You have C grade')
    elif average>=60:
        print('You have D grade')
    elif average>=50:
        print('You have E grade')
    elif average<50:
        print('You have F grade')
def check_result(average):
    if average<40:
        print('You have less than 40 : Fail')
    else:
        print("You have more than 40 : pass")

def highest_mark(sub1,sub2,sub3,sub4,sub5):
    if sub1>sub2 and sub1>sub3 and sub1>sub4 and sub1>sub5 :
        print(f'Highest Mark :Subject 1 {sub1}')
    if sub2>sub1 and sub2>sub3 and sub2>sub4 and sub2>sub5 :
            print(f'Highest Mark :Subject 2 {sub2}')
    if sub3>sub2 and sub3>sub1 and sub3>sub4 and sub3>sub5 :
            print(f'Highest Mark :Subject 3 {sub3}')
    if sub4>sub2 and sub4>sub3 and sub4>sub1 and sub4>sub5 :
            print(f'Highest Mark :Subject 4 {sub4}')
    if sub5>sub2 and sub5>sub3 and sub5>sub4 and sub5>sub1 :
            print(f'Highest Mark :Subject 5 {sub5} ')

# def display_topper():
#     pass

display_students('Jerin',24,'ai11','Physics')
calculate_total(50,50,40,45,70)
calculate_grade(average=51)
check_result(average=51)
highest_mark(50,50,40,45,70)