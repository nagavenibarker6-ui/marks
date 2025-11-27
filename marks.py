import sys
if:
n1 = sys.argv[1]
n2 = sys.argv[2]
n3 = sys.argv[3]
n4 = sys.argv[4]
n5 = sys.argv[5]
else:
n1 =90
n2 =80
n3 =70
n4 =60
n5 =50
avg= n1+n2+n3+n4+n5/5
if(avg>=90):
  grade='A'
  elif(avg>80):
    grade='B'
  elif(avg>60):
    grade='C'
  elif(avg>45):
    grade='D'
  else:
   grade='Fail'
print("Average marks:",avg)
print("Grade:",grade)

