# a-z
# 0-9
# @ one only 
# . _ only one 
# ^ for 1st condition in regx
# in regx when searching something use \
# in regx ? --> show two states 0,1 if something present then 1 otherwise 0 and if both present then also 0 
# \w use to search in string
# {0,0}--> for position ,{0,0}$--> from other end means backward position
# for check in regx a module we used a function --> search is used
# re is a module 
import re
email_condition= "^[a-z]+[\._]?[a-z 0-9]+[@]\w+[.]\w{2,3}$"
user_email=input("Enter your Email : ")

if re.search(email_condition,user_email):
    print("Right Email ")
else:
    print("Wrong Email ")
# aiman348@gmail.com
