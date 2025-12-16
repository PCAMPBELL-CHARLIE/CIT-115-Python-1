# welcome message
print("Perry's Temp Converter:")

# temperature input
entered_temp = float(input('Enter a temperature:'))

# input whether the temp is F or C
degree_type = (input('Is the temp F for Fahrenheit or C for Celsius?'))

convert_to_celsius = (5.0 / 9) * (entered_temp - 32)
convert_to_fahrenheit = ((9.0 / 5.0) * entered_temp)+32


if degree_type == 'F' or degree_type == 'f':
    if entered_temp > 212:
        print('Temp can not be > 212')

    elif entered_temp <= 212:
         print(f'The Fahrenheit equivalent is: {convert_to_fahrenheit:,.1f}')
         
elif degree_type == 'C' or degree_type == 'c':
    if entered_temp <= 100:
        print(f'The Celsius equivalent is: {convert_to_celsius:,.1f}')

    elif entered_temp > 100:
        print('Temp can not be > 100') 

else:
    print('You must enter a F or C')
