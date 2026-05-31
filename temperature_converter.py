my_list = ['kelvin', 'fahrenheit', 'celsius']
def kelvin_conversion(to_scale, temp):
    if temp < 0:
        return False, "Can't be below Zero Kelvin (Absolute Zero)"
    match to_scale:
        case "fahrenheit":
            new_temp = (temp -273) * (9/5) + 32
        case "celsius":
            new_temp = temp - 273
        case "kelvin":
            new_temp = temp
    return round(new_temp, 4)
def fahrenheit_conversion(to_scale, temp):
    if temp < -459.4:
        return False, "Can't be below -459.4 Fahrenheit (Absolute Zero)"
    match to_scale:
        case "celsius":
            new_temp = (temp -32) * (5/9)
        case "kelvin":
            new_temp = (temp - 32) * (5/9) + 273
        case "fahrenheit":
            new_temp = temp
    return round(new_temp, 4)
def celsius_conversion(to_scale, temp):
    if temp < -273:
        return False, "Can't be below -273 Celsius (Absolute Zero)"
    match to_scale:
        case "kelvin":
            new_temp = temp + 273
        case "fahrenheit":
            new_temp = temp * (9/5) + 32
        case "celsius":
            new_temp = temp
    return round(new_temp, 4)
# Main Program Loop
print("-"*30+"\nWelcome to Our Temperature converter\n" + "-"*30)
print("Convert from:-")
for tem in my_list:
    print(tem.capitalize()+"    ", end="")
print("\n"+"-"*30)
# Get From Scale
while True:
    mode = input("=> ").strip().lower()
    print("-"*30)
    if mode not in my_list:
        print("Not A valid Temperature\n"+"-"*30)
        continue
    break
# Get Temp Value
while True:
    try:
        print(f"Type the temperature on the {mode} scale:\n"+"-"*30)
        temp = float(input("=> ").strip())
        print("-"*30)
        break
    except ValueError:
        print("-"*30)
        print("Not A Valid Temperature\n"+"-"*30)
# Get To scale
while True:
    print(f"Type the scale to which you are converting:\n"+"-"*30)
    to = input("=> ").strip().lower()
    print("-"*30)
    if to not in my_list:
        print("Not A valid Temperature\n"+"-"*30)
        continue
    break
# Get the required Temperature
match mode:
    case "kelvin":
        ans = kelvin_conversion(to, temp)
    case "fahrenheit":
        ans = fahrenheit_conversion(to, temp)
    case "celsius":
        ans = celsius_conversion(to, temp)
# Check for Errors
if isinstance(ans, tuple):
    print(f"ConversionError: {ans[1]}\n"+"-"*30)
else:
    print(f"{temp} {mode} = {ans} {to}\n"+"-"*30)