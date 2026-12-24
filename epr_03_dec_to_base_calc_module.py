__author__ = "9078084, Aljajeh"

def decimalToBasis():
    """ Converts a positive base-10 integer into a given base (2 to 36)
    and prints each division step to the console. Returns the result
    """
    DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    inputNum = input("enter the num you want to convert, positive only: ")

    while not inputNum.isdigit():
        print("invalid input, please try again")
        inputNum = input("enter the num you want to convert, positive only: ")

    inputNum = int(inputNum)

    while inputNum < 0 : # had to seperate the testing logic to avoid any int-string-type errors
        print("invalid input, please try again")
        inputNum = input("enter the num you want to convert, positive only: ")

    inputBase = input("enter the base you want to convert to, between 2 and 36: ")

    while not inputBase.isdigit():
        print("invalid base input, please try again")
        inputBase = input("enter the base you want to convert to, between 2 and 36: ")

    inputBase = int(inputBase)

    while not (2 <= inputBase <= len(DIGITS)): # same seperation here
        print("invalid base input, please try again")
        inputBase = input("enter the base you want to convert to, between 2 and 36: ")

    # start function logic

    remainders = []
    current = inputNum

    while current > 0:
        quotient, remainder = divmod(current, inputBase)
        digit_char = DIGITS[remainder]
        
        # Step-by-step console output
        print(f"{current} : {inputBase} = {quotient} Rest {remainder} ({digit_char})")
        
        remainders.append(digit_char)
        current = quotient

    # Reverse collected digits (since remainders were found from right to left)
    result = "".join(reversed(remainders))
    print("function excuted succesfully, back to the main program :)")
    return result

if __name__ == "__main__":
    converted = decimalToBasis()
    print(converted)