# starting amount invested
principal_investment = float(input('Enter the starting principal: '))

# find the interest rate
interest_rate = float(input('Enter the annual interest rate: '))

# interest rate conversion
interest_percentage = interest_rate / 100

# amount of times the interest is compounded
compounding = int(input('How many times per year is the interest compounded? '))

# years of earning interest on account
number_period = int(input('For how many years will the account earn interest? '))

# compound period calculation
compound_period = compounding * number_period

#compund interest calculation
compound_interest = interest_percentage/compounding

# calculate future value
future_value = principal_investment*(1 + compound_interest)**compound_period

print (f'At the end of 2 years you will have $ {future_value:.2f}')
