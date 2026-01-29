name=input("Enter your name")
mail=input("Enter your mail")
number=input("Enter your phone number")
age=int(input("Enter your age"))
flag=0
if len(name)>=2 and name[0]!=" " or name[-1]!=" ":
    flag=flag+1
if mail.count("@")>=1 and mail.count(".")>=1 and mail[0]!="@":
    flag=flag+1
if len(number)==10 and number.isdigit() and number[0]!=0 :
    flag=flag+1
if age>=18 and age<=60:
    flag=flag+1
else:
    flag=0

if flag==4:
    print("User profile is VALID")
else:
    print("User profile is NOT VALID")