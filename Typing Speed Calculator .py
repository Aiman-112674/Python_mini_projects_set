# use for calculating the speed of typing per minute
# time --> is a module 
# * all functionas can be used directly
# we are going to use timw function from time module 
# it give us the time 

from time import *   
import random as r

def mistake(partest,usertest):
    error=0
    for i in range (len(partest)):
        try:
            if partest[i] != usertest[i]:
                error= error+1
        except:
            error=error+1
    return error

def speed_time (time_s,time_e,userinput):
    time_delay = time_e - time_s
    time_R = round(time_delay,2)
    speed = len(userinput)/time_R
    return round(speed)





test = ["The sky turned a deep shade of orange "
          "the sun set behind the mountains",
          "A cat sat on the windowsill" ]

test1= r.choice(test)
print(" ****** Typing speed ******")
print(test1)
print()
print()
time_1 = time()
testinput= input("Enter : ")
time_2= time()

print("speed : " ,speed_time(time_1,time_2,testinput), "w/sec")
print("Error : " ,mistake(test1,testinput) )




        






