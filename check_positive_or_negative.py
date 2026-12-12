print("==========================================")
print("       POSITIVE OR NEGATIVE NUMBER CHECK")
print("==========================================")
num = float(input("\nEnter a number: "))
if num > 0:
    print("\nResult: The given number is POSITIVE.")

elif num < 0:
    print("\nResult: The given number is NEGATIVE.")

else:
    print("\nResult: The given number is ZERO.")
print("\n------------------------------------------")
print("              NUMBER DETAILS")
print("------------------------------------------")

print("Entered Number :", num)
if num > 0:
    print("Number Type    : Positive")
    print("Explanation    : Number is greater than zero.")

elif num < 0:
    print("Number Type    : Negative")
    print("Explanation    : Number is less than zero.")

else:
    print("Number Type    : Zero")
    print("Explanation    : Number is neither positive nor negative.")

print("------------------------------------------")
print("Program Executed Successfully!")
print("Thank You!")
print("==========================================")
