print("Execution started")
try:
    a= int(input("Enter first number : "))
    b= int(input("Enter secound number : "))
    c= a/b
except ZeroDivisionError as ze:
    print("Exception occured : ",ze)
except ValueError as ve:
    print("Exception Occured : ",ve)
except Exception as e:
    print("Exception occured ",e)
else:
    print("Result : ",c)
    
finally:
    print("Finally block executed....")
    
print("Execution completed") 