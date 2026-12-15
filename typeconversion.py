#type conversion - converting one data type to another data type
# types of type conversion - implicit type conversion , explicit type conversion
# implicit type conversion - python automatically converts one data type to another data type like int to float , float to complex etc. without any loss of data

print(5 + 2.0) # int to float
print(5 + 2j) # int to complex
print(2.0 + 3j) # float to complex


# explicit type conversion - we have to explicitly convert one data type to another data type using built-in functions like int() , float() , str() , bool() etc.
print(int(5.0)) # float to int
print(float(5)) # int to float

num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
error_result= num1 + num2
print("this is error result" , error_result) # this will give an error because num1 and num2 are strings and we cannot add strings and integers
result = int(num1) + int(num2)
print(result)

