'''
This program converts values between different units of distance, weight, and temperature.
It allows the user to select a conversion, enter a value, and displays the converted result.
'''

print()
print("** UNIT CONVERTER **")
print()

conversions_available =  [(1, 'km', 'mi'),
                          (2, 'mi', 'km'),
                          (3, 'kg', 'lbs'),
                          (4, 'lbs', 'kg'),
                          (5, '°F', '°C'),
                          (6, '°C', '°F')
                          ]

print("Conversions available: ")
print()

for conversion_number, from_unit, to_unit in conversions_available:
    print(f'{conversion_number}) {from_unit} -> {to_unit}')

print()
conversion = int(input("Enter the number of the conversion to use: "))
if conversion>=1 and conversion<=6:
    conversion_index = int(conversion) - 1
else:
    print("Wrong input")
    raise SystemExit

conversion_number, from_unit, to_unit = conversions_available[conversion_index]
print()
from_value = float(input(f'Enter {from_unit}: '))
print()

if conversion_number == 1:
    to_value = from_value * 0.62
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')

elif conversion_number == 2:
    to_value = from_value  * 1.61
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')

elif conversion_number == 3:
    to_value = from_value  * 0.45
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')

elif conversion_number == 4:
    to_value = from_value  * 2.22
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')

elif conversion_number == 5:
    to_value = (from_value - 32) / 1.8
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')

elif conversion_number == 6:
    to_value = from_value  * 1.8 + 32
    print(f'{from_value:.2f} {from_unit} = {to_value:.2f} {to_unit}')
