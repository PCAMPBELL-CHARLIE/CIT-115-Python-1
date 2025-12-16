#input the name of student
STUDENT_NAME = input('Name of person that we are calculating the grades for: ')
#input for test scores
TEST_1 = int(input('Test 1: '))
TEST_2 = int(input('Test 2: '))
TEST_3 = int(input('Test 3: '))
TEST_4 = int(input('Test 4: '))


if TEST_1 < 0 or TEST_2 < 0 or TEST_3 < 0 or TEST_4 < 0:
    print("Test scores must be higher than 0")
    exit()

#find the lowest grade
if TEST_1 <= TEST_2 and TEST_1 <= TEST_3 and TEST_1 <= TEST_4:
    low_grade = TEST_1

elif TEST_2 <= TEST_1 and TEST_2 <= TEST_3 and TEST_2 <= TEST_4:
    low_grade = TEST_2

elif TEST_3 <= Test_1 and TEST_3 <= TEST_2 and TEST_3 <= TEST_4:
    low_grade = TEST_3

else:
    low_grade = TEST_4

sLowest = low_grade

#calculate average
average = float(TEST_1 + TEST_2 + TEST_3 + TEST_4)/4

#average without the low grade
drop_average = float(TEST_1 + TEST_2 + TEST_3 + TEST_4 - sLowest)/3

#drop lowest grade prompt
drop_lowest = input('Do you wish to Drop the Lowest Grade Y or N? ')

#if statement on whether you want to drop low grade with each output
if drop_lowest == 'N' or drop_lowest == 'n':
    print(f'{STUDENT_NAME} test average is: {average:,.1f}')

#what will print if any score is 0 or less
elif drop_lowest == 'Y' or drop_lowest == 'y':
    print(f'{STUDENT_NAME} test average is: {drop_average:,.1f}')#average if grade is dropped

else:
    print('Enter Y or N to Drop the Lowest Grade.')

#convert the average to letter grade
grade = float(average or drop_average)
if grade >= 97.0:
    grade = 'A+'
elif grade >= 94.0:
    grade = 'A'
elif grade >= 90.0:
    grade = 'A-'
            
elif grade >= 87.0:
    grade = 'B+'
elif grade >= 84.0:
    grade = 'B'
elif grade >= 80.0:
    grade = 'B-'
        
elif grade >= 77.0:
    grade = 'C+'
elif grade >= 74.0:
    grade = 'C'
elif grade >= 70.0:
    grade = 'C-'
        
elif grade >= 67.0:
    grade = 'D+'
elif grade >= 64.0:
    grade = 'D'
elif grade >= 60.0:
        grade = 'D-'
        
elif grade <= 59.9:
    grade = 'F'

#grade output
print(f'Letter Grade for the test is: {grade}')
