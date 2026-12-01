# Unit Converter

## Internship Details

**Intern ID:** CITS9940

## 1. Project Overview

The **Unit Converter** is a Python-based utility that converts values between different units of distance, weight, and temperature.

It provides six conversion options, including kilometres to miles, miles to kilometres, kilograms to pounds, pounds to kilograms, Fahrenheit to Celsius, and Celsius to Fahrenheit. The user selects a conversion, enters a value, and receives the converted result.

## 2. Source Code Details / Explanation

The project is developed using Python's built-in features without requiring any external libraries.

The source code is divided into the following components:

**Conversion Options:** A list stores the available conversions along with their corresponding numbers and units.

**Conversion Menu:** A loop displays all six conversion options for the user to select.

**User Input:** The input() function accepts the conversion choice and the value to be converted.

**Conversion Calculations:** Conditional statements select the appropriate mathematical formula based on the user's choice.

**Result Display:** The converted value is displayed along with the original value and their respective units, formatted to two decimal places.

## 3. Instructions to Run

### Requirements

- Python 3.x

- No external libraries or additional installations are required.

### Execution Steps

1. Clone or download this repository.

2. Open the project folder in a code editor or terminal.

3. Run the following command:

```bash
python unit_converter.py
```
4. Select one of the six available conversion options.

5. Enter the value when prompted.

6. The program displays the converted result.

**Note:** Enter a valid conversion number between 1 and 6 to perform the conversion.

## 4. Output

The program displays a menu of available conversions and calculates the result based on the user's selection.

### Available Conversions

- Kilometres (km) to Miles (mi)

- Miles (mi) to Kilometres (km)

- Kilograms (kg) to Pounds (lbs)

- Pounds (lbs) to Kilograms (kg)

- Fahrenheit (°F) to Celsius (°C)

- Celsius (°C) to Fahrenheit (°F)

### Sample Output
```bash
** UNIT CONVERTER **

Conversions available:

1) km -> mi
2) mi -> km
3) kg -> lbs
4) lbs -> kg
5) °F -> °C
6) °C -> °F

Enter the number of the conversion to use: 1

Enter km: 10

10.00 km = 6.20 mi
```
### Execution Evidence

A screenshot demonstrating the program's execution, including the conversion menu, user input, and converted result, is included below.

### Program Execution

![Unit Converter Execution](Screenshots/unit-converter-output.png)