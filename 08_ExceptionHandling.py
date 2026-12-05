# Exception Handling


# Exception Handling Definition
# Exception Handling ka matlab hai program me aane wali runtime problems
# (exceptions) ko identify karke unhe properly handle karna, taaki program
# unexpectedly crash na ho.

# Simple words:
# Exception Handling → "Error/exception aane par program ko safely handle karna."
# Python me Exception Handling ke liye mainly:
# try, except, else, finally aur raise keywords use hote hain.


# Error kya hota hai?
# Error ek problem hai jo program ke execution ko fail ya stop kar sakti hai.
#
# Example:
# print("Hello"
# Yahan closing ')' missing hai, isliye SyntaxError aayega.

# Errors ko broadly samajhne ke liye:
# 1. Syntax Error  → Code ka syntax Python ke rules ke according galat hai.
# 2. Runtime Error / Exception → Syntax correct hai, lekin program run hote
#    time koi unexpected problem hoti hai.
#
# Example:
# print(10 / 0)
# Syntax correct hai, lekin runtime par ZeroDivisionError hota hai.


# Exception kya hoti hai?
# Exception ek abnormal/unexpected event hai jo program ke normal flow ko
# interrupt karti hai.
#
# Example:
# number = int("abc")
# → ValueError


# Important:
# Har exception ek problem hai, lekin har problem ko same tarike se handle
# nahi kiya jata.

# Exception Handling ka main purpose:
# 1. Program ko crash hone se bachana
# 2. User ko meaningful message dena
# 3. Alternative/fallback logic execute karna
# 4. Program ka normal flow maintain karna
# 5. Debugging aur maintenance ko easy banana


# Error vs Exception
#
# Error:
# → General term hai kisi problem/failure ke liye.
#
# Exception:
# → Python ka specific mechanism/object hai jo runtime par abnormal
#   condition ko represent karta hai aur raise hota hai.
#
# Example:
# 10 / 0
# → ZeroDivisionError exception raise hoti hai.
#
# SyntaxError:
# → Syntax ki problem hoti hai aur normally try-except se us code ko
#   runtime par catch nahi kiya ja sakta.


# Python Exception Hierarchy (Basic)
#
# BaseException
# ├── Exception
# │   ├── ArithmeticError
# │   │   └── ZeroDivisionError
# │   ├── LookupError
# │   │   ├── IndexError
# │   │   └── KeyError
# │   ├── TypeError
# │   ├── ValueError
# │   ├── NameError
# │   ├── AttributeError
# │   ├── FileNotFoundError
# │   └── ImportError / ModuleNotFoundError
#
# Most application-level exceptions Exception class ke under hoti hain.
# BaseException ke direct children (jaise KeyboardInterrupt, SystemExit)
# ko generally normal application error handling me catch nahi karna chahiye.


# 1. Basic try-except
# Syntax:
# try:
#     # Risky code
# except:
#     # Exception aane par ye code chalega

try:
    number = int(input("Enter a number: "))
    print(10 / number)
except:
    print("Something went wrong.")


# try:
# → Jis code se exception aa sakti hai, use try block me rakhte hain.
# except:
# → Agar try block me exception aaye to except block execute hota hai.


# 2. Specific Exception Handle Karna
# Generic except ke bajay specific exception handle karna better practice hai.
# Syntax:
# try:
#     # risky code
# except ExceptionType:
#     # handle exception

try:
    number = int(input("Enter number: "))
    print(10 / number)
except ValueError:
    print("Please enter a valid integer.")
except ZeroDivisionError:
    print("Number cannot be zero.")


# 3. Multiple Exceptions
# Agar same handling dono exceptions ke liye chahiye:
# Syntax:
# except (ExceptionType1, ExceptionType2):

try:
    number = int(input("Enter number: "))
    result = 100 / number
except (ValueError, ZeroDivisionError):
    print("Invalid input or division by zero.")


# 4. Exception Object ko Capture Karna
# 'as e' ke through exception object ko variable me store kar sakte hain.
# Syntax:
# except ExceptionType as e:
#     print(e)

try:
    number = int("abc")
except ValueError as e:
    print("Exception:", e)

# e me actual exception ka message mil sakta hai.


# 5. Generic Exception
# Exception class ko catch karke most normal exceptions handle ki ja sakti hain.
# Syntax:
# except Exception as e:

try:
    result = 10 / 0
except Exception as e:
    print("Error:", e)

# Important:
# except Exception as e ko blindly har jagah use nahi karna chahiye.
# Specific exception catch karna usually better hota hai.


# 6. try-except-else
# else block tab execute hota hai jab try block me Koi exception nahi aati.
# Syntax:
# try:
#     # risky code
# except ExceptionType:
#     # exception handling
# else:
#     # exception nahi aayi

try:
    number = int(input("Enter number: "))
except ValueError:
    print("Invalid number.")
else:
    print("Valid number:", number)

# Flow:
# try → exception aayi → except
# try → exception nahi aayi → else


# 7. try-except-finally
# finally block almost always execute hota hai, chahe exception aaye ya nahi.
# Syntax:
# try:
#     # risky code
# except ExceptionType:
#     # handle exception
# finally:
#     # cleanup code

try:
    number = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("This will execute.")

# finally ka common use:
# → File close karna
# → Database connection close karna
# → Network/resource cleanup
# → Temporary resources release karna


# 8. try-except-else-finally
# Syntax:
# try:
#     # risky code
# except:
#     # exception handling
# else:
#     # no exception
# finally:
#     # always cleanup

try:
    number = int(input("Enter number: "))
except ValueError:
    print("Invalid input.")
else:
    print("Number:", number)
finally:
    print("Execution completed.")

# Execution order:
# Exception aaye:
# try → except → finally
#
# Exception na aaye:
# try → else → finally


# 9. Nested try-except
# Ek try block ke andar doosra try-except bhi ho sakta hai.

try:
    try:
        number = int("abc")
    except ValueError:
        print("Inner exception handled.")
except Exception:
    print("Outer exception handled.")


# 10. Raising an Exception using raise
# 'raise' keyword ka use manually exception generate karne ke liye hota hai.
# Syntax:
# raise ExceptionType("message")

age = 15

if age < 18:
    raise ValueError("Age must be 18 or above.")

# Note:
# Upar wala example intentionally exception raise karega.
# Production code me raise ko appropriate condition aur handling ke saath use karein.


# 11. raise with try-except

def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or above.")
    return "Eligible"

try:
    print(check_age(15))
except ValueError as e:
    print("Error:", e)


# 12. Re-raising an Exception
# except ke andar sirf 'raise' likhne par currently handled exception ko
# dobara raise kiya ja sakta hai.

try:
    number = 10 / 0
except ZeroDivisionError:
    print("Logging exception...")
    raise

# Note:
# Ye example exception ko intentionally dobara raise karta hai.


# 13. Custom Exception
# Apni application-specific exception banane ke liye Exception ko inherit
# kar sakte hain.
# Syntax:
# class CustomError(Exception):
#     pass

class AgeError(Exception):
    pass

try:
    age = 15
    if age < 18:
        raise AgeError("Age must be 18 or above.")
except AgeError as e:
    print("Custom Exception:", e)


# 14. Custom Exception with __init__

class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Balance {balance} hai, lekin {amount} withdraw karna hai."
        )

try:
    balance = 1000
    amount = 1500

    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
except InsufficientBalanceError as e:
    print(e)


# 15. Common Built-in Exceptions
# ValueError
# → Correct type expected hai, lekin value invalid hai.
#
# int("abc")
# → ValueError
#
# TypeError
# → Incompatible data types ke saath operation.
#
# "10" + 5
# → TypeError
#
# ZeroDivisionError
# → Zero se division.
#
# 10 / 0
# → ZeroDivisionError
#
# IndexError
# → Sequence me invalid index access.
#
# numbers = [10, 20]
# numbers[5]
# → IndexError
#
# KeyError
# → Dictionary me missing key ko [] se access karna.
#
# student = {"name": "Ankit"}
# student["age"]
# → KeyError
#
# NameError
# → Undefined variable use karna.
#
# print(username)
# → NameError
#
# AttributeError
# → Object me unavailable attribute/method access karna.
#
# number = 10
# number.append(5)
# → AttributeError
#
# FileNotFoundError
# → Jo file exist nahi karti use open karna.
#
# open("abc.txt")
# → FileNotFoundError
#
# ModuleNotFoundError
# → Jo module installed/available nahi hai use import karna.
#
# import xyz
# → ModuleNotFoundError


# 16. Dictionary ke saath Exception Handling
# Dictionary me missing key ko [] se access karne par KeyError aati hai.

student = {"name": "Ankit"}
try:
    print(student["age"])
except KeyError:
    print("Age key does not exist.")

# Safer alternative:
print(student.get("age"))
# Output: None


# 17. List ke saath Exception Handling
# Invalid index par IndexError aati hai.
numbers = [10, 20, 30]
try:
    print(numbers[5])
except IndexError:
    print("Index does not exist.")


# 18. TypeError Example

try:
    result = "10" + 5
except TypeError:
    print("Cannot add string and integer.")


# 19. ValueError Example

try:
    age = int("twenty")
except ValueError:
    print("Please enter a valid number.")


# 20. ZeroDivisionError Example

try:
    result = 100 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")


# 21. File Handling with Exception Handling
# File open karte time file missing ho sakti hai.

try:
    file = open("data.txt", "r")
    data = file.read()
    print(data)
except FileNotFoundError:
    print("File not found.")
finally:
    # Better approach: with statement use karna hai.
    pass


# 22. with Statement vs finally for Files
# 'with open()' automatically file ko close kar deta hai.

try:
    with open("data.txt", "r") as file:
        data = file.read()
except FileNotFoundError:
    print("File not found.")


# 23. Exception Handling with Functions

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero."

print(divide(10, 2))
print(divide(10, 0))


# 24. Exception Handling Best Practice
# Specific exception catch karein:
# GOOD:
# except ValueError:
#     ...
# Avoid unnecessary broad handling:
# BAD:
# except:
#     ...
# Specific exception se pata chalta hai ki exactly kaunsi problem handle
# ki ja rahi hai.


# 25. Multiple except ka Order
# Specific exceptions ko pehle aur general exception ko baad me likhna chahiye.

try:
    value = int("abc")
except ValueError:
    print("Value error.")
except Exception as e:
    print("Other error:", e)


# Agar 'except Exception' pehle likh diya, to uske baad ke specific
# handlers unreachable ho sakte hain.
#
# BAD:
#
# try:
#     value = int("abc")
# except Exception:
#     print("General error.")
# except ValueError:
#     print("Value error.")
#
# ValueError, Exception ka subclass hai, isliye general handler pehle
# rakhna incorrect ordering hai.


# 26. Exception Message
# Exception object ko print karke message dekh sakte hain.

try:
    number = 10 / 0
except ZeroDivisionError as e:
    print(type(e))
    print(e)


# 27. type(e) se Exception Type

try:
    int("abc")
except Exception as e:
    print(type(e))
    print(e)


# 28. Exception Handling ka Complete Flow
# try:
#     Risky Code
#        |
#        ├── Exception nahi aayi
#        │      ↓
#        │    else
#        │      ↓
#        └──── finally
#
#        Exception aayi
#             ↓
#           except
#             ↓
#           finally


# 29. Important Keywords
#
# try
# → Risky code ko test karta hai.
#
# except
# → Exception ko handle karta hai.
#
# else
# → Jab exception nahi aati tab execute hota hai.
#
# finally
# → Cleanup ke liye use hota hai aur normally execute hota hai.
#
# raise
# → Manually exception raise karta hai.
#
# Exception
# → Common base class for most application-level exceptions.


# 30. Exception Handling vs if-else
#
# if-else:
# → Expected conditions ko handle karne ke liye useful hai.
#
# Exception Handling:
# → Exceptional/unexpected runtime situations ko handle karne ke liye useful hai.
#
# Example:
#
# if age < 18:
#     print("Not eligible")
#
# Ye normal business condition hai.
#
# Lekin:
#
# try:
#     age = int(user_input)
# except ValueError:
#     print("Invalid input")
#
# Ye invalid input se aane wali exception handle karta hai.


# 31. EAFP vs LBYL
#
# Python me ek common approach hai:
#
# EAFP → Easier to Ask Forgiveness than Permission
# → Pehle operation try karo, exception aaye to handle karo.
#
# Example:
try:
    value = student["age"]
except KeyError:
    value = None
#
#
# LBYL → Look Before You Leap
# → Pehle condition check karo, phir operation perform karo.
#
# Example:
if "age" in student:
    value = student["age"]
else:
    value = None
#
# Dono approaches context ke according useful hain.


# 32. Important Points
#
# 1. try block me risky code likhte hain.
# 2. except exception ko handle karta hai.
# 3. Specific exception handle karna better practice hai.
# 4. else tab chalta hai jab exception nahi aati.
# 5. finally cleanup ke liye use hota hai.
# 6. raise manually exception raise karta hai.
# 7. Custom exception Exception se inherit ki ja sakti hai.
# 8. Exception object ko 'as e' se access kar sakte hain.
# 9. Dictionary ki missing key se KeyError aa sakti hai.
# 10. Invalid list index se IndexError aa sakti hai.
# 11. Wrong value se ValueError aa sakti hai.
# 12. Wrong type operation se TypeError aa sakti hai.
# 13. Zero se divide karne par ZeroDivisionError aati hai.
# 14. File missing hone par FileNotFoundError aa sakti hai.
# 15. Broad 'except:' ko unnecessarily use nahi karna chahiye.
# 16. Specific exceptions ko general Exception se pehle handle karein.
# 17. finally cleanup ke liye especially useful hai.
# 18. with statement resources ko safely manage karne me helpful hai.
# 19. Exceptions ko silently ignore nahi karna chahiye.
# 20. Error message user-friendly hona chahiye, lekin debugging ke liye
#     original exception information bhi useful hoti hai.


# 33. Quick Syntax Revision
#
# try:
#     risky_code
# except SpecificException:
#     handle_error
#
#
# try:
#     risky_code
# except SpecificException as e:
#     print(e)
#
#
# try:
#     risky_code
# except SpecificException:
#     handle_error
# else:
#     success_code
# finally:
#     cleanup_code
#
#
# raise ValueError("Invalid value")
#
#
# class MyError(Exception):
#     pass


# 34. Real-World Example
#
# User se amount lena, validate karna aur division perform karna.
#
def calculate_price(total, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return total / quantity


try:
    total = float(input("Enter total price: "))
    quantity = int(input("Enter quantity: "))

    price_per_item = calculate_price(total, quantity)

except ValueError as e:
    print("Invalid input:", e)

else:
    print("Price per item:", price_per_item)

finally:
    print("Calculation completed.")


# 35. Final Summary
#
# Exception Handling:
# → Runtime exceptions ko safely handle karne ka mechanism hai.
#
# Main syntax:
# try → risky code
# except → error handle
# else → success case
# finally → cleanup
# raise → manually exception generate
#
# Remember:
# Syntax Error ≠ Runtime Exception
# ValueError ≠ TypeError
# KeyError ≠ IndexError
#
# Interview Line:
# "Exception handling is a mechanism used to handle runtime exceptions
# gracefully using try, except, else, finally, and raise, so that the
# application can respond to failures without unexpectedly terminating."
