def reverse(s):
    str = " "
    for i in s:
        str = i + str
    return str 
s = input("enter the string:")
print("The original string is : ", s)
print("The reversed string is :",reverse(s))#print using function call