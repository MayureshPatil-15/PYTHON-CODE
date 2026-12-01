a=int(input("Enter a no for a Table:"))
k=int(input("Enter a no till where you want a table:"))
i=1
#print a table
for i in range(1 ,k+1):
    print(a,"*",i,"=",a*i)



    # for counting apositive no in t5he list
list=[3,6,8,-1,-4,9,12]
b=int(len(list))
j=0
for i in  list:
     if i>0:
           j= j+1
print("found a positive no is: ",j)
