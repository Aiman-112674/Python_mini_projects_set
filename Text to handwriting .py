import pywhatkit as pw

txt=input("Enter Your Message: ")

# its a fucntion in this pw to convert text into handwriting 
# 3 parameters are given in this handwriting function 
# 1st one is the txt which is to convert in handwriting
# 2nd---you will choose the name of the file bcz this function show the handwriting means
#  output in the file format so if you dont select the name it will be automatically
#  named it png
# 3rd one is the parameter ---color of the handwriting if you dont choose then its blue 

pw.text_to_handwriting(txt,"Project.png",[0,0,138])
print("End")