n=int(input("enter the number to be converted "))
b=int(input("enter the number to base "))
d=int(input("enter the destination base "))
if b in range(2,36):
    if d in range(2,36):
        def convert_to_decimal(n, b):
            decimal_value = 0
            power = 0
            while n > 0:
                digit = n % 10
                decimal_value += digit * (b ** power)
                n //= 10
                power += 1
            return decimal_value

        def convert_from_decimal(decimal_value, d):
            if decimal_value == 0:
                return "0"
            result = ""
            while decimal_value > 0:
                remainder = decimal_value % d
                if remainder < 10:
                    result = str(remainder) + result
                elif remainder == 10:
                    result = 'A' + result
                elif remainder == 11:
                    result = 'B' + result
                elif remainder == 12:
                    result = 'C' + result
                elif remainder == 13:
                    result = 'D' + result
                elif remainder == 14:
                    result = 'E' + result
                elif remainder == 15:
                    result = 'F' + result
                elif remainder == 16:
                    result = 'G' + result
                elif remainder == 17:
                    result = 'H' + result
                elif remainder == 18:
                    result = 'I' + result
                elif remainder == 19:
                    result = 'J' + result
                elif remainder == 20:
                    result = 'K' + result
                elif remainder == 21:
                    result = 'L' + result
                elif remainder == 22:
                    result = 'M' + result
                elif remainder == 23:
                    result = 'N' + result
                elif remainder == 24:
                    result = 'O' + result
                elif remainder == 25:
                    result = 'P' + result
                elif remainder == 26:
                    result = 'Q' + result
                elif remainder == 27:
                    result = 'R' + result
                elif remainder == 28:
                    result = 'S' + result
                elif remainder == 29:
                    result = 'T' + result
                elif remainder == 30:
                    result = 'U' + result
                elif remainder == 31:
                    result = 'V' + result
                elif remainder == 32:
                    result = 'W' + result
                elif remainder == 33:
                    result = 'X' + result
                elif remainder == 34:
                    result = 'Y' + result
                elif remainder == 35:
                    result = 'Z' + result
                else:
                    decimal_value //= d
            return result

        decimal_value = convert_to_decimal(n, b)
        converted_value = convert_from_decimal(decimal_value, d)
        print("converted value = ", converted_value)
    else:
        print("Destination base must be between 2 and 36.")

    