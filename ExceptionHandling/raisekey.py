class InvalidAgeError(Exception):
    pass
try:
    age = int(input("Enyter your age : "))
    if age <18:
        raise InvalidAgeError("you are not elegible to vote")
    print("you are elegible to vote")
except InvalidAgeError as e:
    print("Invalid age error : ",e)
except ValueError as ve:
    print("Ivalid input : ",ve)
finally:
    print("program Execution completed")
    