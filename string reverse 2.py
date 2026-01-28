def reverse(string):
    string = string[::-1]
    return string
s =input("enter the string:")
print("The original string is : ", s) 
print("The reversed string is:",reverse(s))#print using function call