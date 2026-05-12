file_read = open("codingal.txt",'r')
print("File in Read mode..")
print(file_read.read())
file_read.close()

filew=open('codingal.txt','w')
filew.write("File in write mode..")
filew.write("Hi! I am penguin. I am 5 years old.")
filew.close()

a=open('codingal.txt','a')
a.write("\n File in append mode..")
a.write("Hi! I am penguin. I am 20 years old.")
a.close()