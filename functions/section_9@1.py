#Use map() to convert a list of temperatures in Celsius to Fahrenheit. Formula: F = (C ×9/5) + 32
del list
temperatures=[28,26,31,33,34,27]
def fah(x):
    return (x*9/5)+32
result=list(map(fah, temperatures))
print(result)

