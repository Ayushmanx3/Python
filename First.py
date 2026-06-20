# Types of Loop - 
# While 
# For

# '''i=0
# a='ayushman'


# while(i<len(a)):
#     print(f"{i}- {a[i]}")
#     i+=1
    
# print("\n")

# # for directly works in list truple & str
# for i in a:
#     print(i)
 
# else:
#     print("done")

# # break & cont

# for i in range(15):
#     if(i==7):
#      break
#     print(i)
#     pass

# for i in range(5):
#    if(i==4):
#       continue
#    print(i)'''


# if else & elif
    
# a=int(input("Enter Your Marks : "))

# if(100>a and 90<a):
#     print("grade A")

# elif(90>=a and 80<a):
#     print("grade B")
# elif(80>=a and 70<a):
#     print("grade C")
# else:
#     print("Fail")

# File I/O 

# Read
f= open('1.txt','r')
t= f.read()
print(t)
f.close

# Write & Appenend
f= open('1.txt','w')
t= f.write('La Live')
f.close

f= open('1.txt','a')
t= f.write('\nFrance')
f.close

with open('1.txt','a') as f :
    f.write('\nMeaning Long Live France')

f=open('1.txt')
t=f.readlines()
print(t, type(t))



# f=open('1.txt')
# t=f.readline()
# l=f.readline()
# print(t, l, type(t))
# f.close
i=0

while(i<len(f)):
    ti=f.readline
    print(i)
    i+=1
f.close