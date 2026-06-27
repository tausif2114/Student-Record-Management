# Convert Celsius to Fahrenheit
temperature = int(input("Input temperature: "))
select_temp = input("Choose temperature Celsius as c or Fahrenheit as f: ")
match select_temp:
    case "f":
        f = (temperature -32) * 5/9
        print("Temperature in Celsius is: " + str(f) + " C")
    case "c":
        c = (temperature * 1.8) + 32
        print("Temperature in Fahrenheit is: " + str(c) + " F")
    case _:
        print("Invalid selection, please select c or f only")