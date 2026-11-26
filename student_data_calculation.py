#--Question 1 ---------------------------------
#-------Student Data Calculations--------------
#----------------------------------------------




def calculate_total(marklist):
    sum1=0
    for subject in range (len(marklist)):
        sum1=sum1+marklist[subject]
    average = sum1/len(marklist)
    print(f"Average mark is : {average}")
    return sum1


def more_40(marklist):
    count=0
    for i in range (len(marklist)):
       if marklist[i]>=40:
             count+=1
    return count
def less_40(marklist):
    count=0
    for i in range (len(marklist)):
        if marklist[i]<40:
           count+=1
    return count


student_name = 'Jerin'
student_id= 'ICT1100'
age= 24
attendance =True
subject=[35,45,40,30,49]
subject_name=('Physics','Maths','Biology','Chemistry','English')
print(f"Student Name : {student_name} | Student Age : {age} | Student Id {student_id}")
print(f"Total Mark is : {calculate_total(marklist=subject)}")
print(f"Higher Mark is : {more_40(marklist=subject)}")
print(f"Less Mark is : {less_40(marklist=subject)}")
