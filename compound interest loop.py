#true statements to get initial inputs

while True:
    try:#input initial deposit
        fDeposit = float(input('What is the Original Deposit (positive value): '))
        if fDeposit <= 0:
            print('Input must be a positive numeric value')

        else:
            break
    except ValueError:
        print('Must be a numeric value')

#input validation for the rate
while True:
    try:#input interest rate
        interest_rate = float(input('What is the Interest Rate (positive value): '))
        if interest_rate <= 0:
            print('Input must be a positve numeric value')
        else:
            break
    except ValueError:
        print('Must be a numeric value')

#find out the amount of months
while True:
    try:
        iMonths = int(input('What is the Number of Months (positve number): '))
        if iMonths <= 0:
            print('Input must be a positive numeric value')
        else:
            break
    except ValueError:
        print('Must be a numeric value')

#user inputs their overall finacial goal
while True:
    try:
        set_goal = float(input('What is the Goal Amount (can enter 0 but not negative): '))
        if set_goal < 0:
            print('Input must be 0 or greater')
        else:
            break
    except ValueError:
        print('Input must be a numeric value')

#get compound interest and compound period variables
comp_rate = interest_rate / 100
comp_interest = comp_rate / iMonths

amount_so_far = fDeposit
#plug all data gathered into equation
#and loop until the number of months is reached

for iMonths in range(1, iMonths + 1):
    fInterest = amount_so_far * comp_interest
    amount_so_far += fInterest
    print(f'Month {iMonths} Account Balance is: ${amount_so_far:,.2f}')

#get the total months until goal is reached
iMonths_Goal = 0
while amount_so_far < set_goal:
    fInterest = amount_so_far * comp_interest
    amount_so_far += fInterest
    iMonths_Goal +=1
#output for goal and how many months it will take
if iMonths_Goal >0:
    print(f'It will take: {iMonths_Goal} months to reach the goal of ${set_goal:,.2f}')

 

        

 
