
# 1. Check if you want to use pre built error or create custom error
# 2. Create a class whihc inherits from Exception 
# 3. Raise 
# 4. Catch it


# Custom Error
# Pre Built
# Exception Class


class NegativeNumberError(Exception):
    """Custom Negative Error"""
    pass 

def process(x):
    if x<0:
        raise NegativeNumberError(f"Negative Value Not Allowed: You Entered -  {x}")
    return x*10 

try:
    print(process(-5))

except NegativeNumberError as e:
    print(e)

try:
    a=10/0
    b=int(input("Enter Number"))

except ZeroDivisionError:
    print("Division with Zero Not Allowed. Consider Entering a Non Zero Value in Denominator")

except ValueError:
    print("You Entered an Alphanumeric Number. Consider Entering an Integer")

except Exception as e:
    print(e)

class ConversionError(Exception):
    """Raised when conversion to integer fails."""
    pass

try:
    x = int('abc')  # This will raise ValueError
except ValueError as e:
    raise ConversionError("Failed to convert input to integer.") from e



class InvalidAgeError(Exception):
    pass 

def check_age(age):
    if age<0:
        raise InvalidAgeError("Age Cannot be Negative")
    return age 

try:
    age=int(input("Enter Your Age: "))
    valid_age= check_age(age)

except ValueError:
    print("Not a Valid Number. Enter an Integer")

except InvalidAgeError as e:
    print("Custom Error", e)

except Exception as e:
    print(e)

else:
    print("Valid Age= ",valid_age )

finally:
    print("Execution Completed")








