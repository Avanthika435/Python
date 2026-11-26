#list
#[2,5,6,8]
#list()

# lst=[2,5,6,8]
# print(lst)
# print(type(lst))   #define
#
# lst_1=[2,5,6,8,'python']
# print(lst_1)     #Hetrogenous
#
# lst_2=[2,5,6,8,'python','power bi']
# print(lst_2)     #Duplicate

# lst=[2,4,5,6,8]
# lst[2]=25
# print(lst)

# lst=[1,2,3,4,5,6,7,8,9]
# for i in lst:
#     print(i)

#print the sum of all the numbers in a list
# lst=[2,4,5,7,8]
# sum=0
# for i in lst:
#     sum=sum+i
# print(sum)

#print all even numbers
# lst=[1,2,3,4,5,6,7,8,9]
# for i in lst:
#     if i%2==0:
#         print(i)

#sum()
#print(sum(lst))

#max()
#print(max(lst))
#print(min(lst))





#start
#end
# lst=[]
# start=int(input('enter the start number:'))
# end=int(input('enter the end number:'))
# for i in range(start,end+1):
#     lst.append(i)
# print(lst)

#fibonacci series #0,1,1,2,3,5,8,13,21,34
# a=0  #fixed number
# b=1
# for i in range(1,11):
#     print(a,end=',')   #stragith line print
#     c=a+b
#     a=b
#     b=c

#fibonacci series in list
# a=0
# b=1
# lst=[]
# for i in range(10):
#     lst.append(a)
#     c=a+b
#     a=b
#     b=c
# print(lst)

#[1,3,5,4,2,3]  #input
#[1*1,3*2,5*3...]  #output

# lst=[1,3,5,4,2,3]
# lst1=[]
# pos=1
# for i in lst:
#     n=i**pos
#     lst1.append(n)
#     pos=pos+1    #pos change use syntax
# print(lst1)

#[2,4,5,8,9,10]  #inp
#[2,5,7,11,13,15]  #out
# lst=[2,4,5,8,9,10]
# lst1=[]
# sum=0
# for i in lst:
#     n=i+sum
#     lst1.append(n)
#     sum=sum+1
# print(lst1)
# #
# lst=[15,3,10,6,9,7]  #sum of all=50
# # # #[35,47,40,44,41,43]  #50-15=35
# lst1=[]
# sum=0
# for i in lst:
#     n=50-i
#     lst1.append(n)
#     sum=sum+1
# print(lst1)

# lst=[4,7,2,9,5]
# lst1=[]
# # lst1=[4,8,4,12,9]
# sum=0
# for i in lst:
#     n=i+sum
#     lst1.append(n)
#     sum=sum+1
# print(lst1)

# lst=[2,4,6,3]
# # lst1=[17,19,21,18]
# lst1=[]
# sum=0
# for i in lst:
#     n=15+i
#     lst1.append(n)
#     sum=sum+1
# print(lst1)

# lst=[3,5,7,2,4]
# # lst1=[7,11,15,5,9]
# lst1=[]
# for i in lst:
#     n=i*2+1
#     lst1.append(n)
# print(lst1)

# lst=[5,8,3,6,4]
# lst1=[]
# for i in lst:
#     n=i*2
#     lst1.append(n)
# print(lst1)

# lst=[4,7,12,5,9]
# lst1=[]
# for i in lst:
#     n=20-i
#     lst1.append(n)
# print(lst1)

# lst=[6,3,9,4,8]
# lst1=[]
# for i in lst:
#     n=i*i
#     lst1.append(n)
# print(lst1)







#membership
# text='powerbi'
# print(text[0])
#
# print('s' not in text)
#
# lst=[1,2,3,4,5]
# print(5 in lst)

#avoid duplicates
# lst=[1,1,1,1,1,2,2,2,2,3,3,3,4,4,5,5,6,6,7]
# lst1=[]
# for i in lst:
#     if i not in lst1:
#         lst1.append(i)
# print(lst1)

lst=['mom','dad','son','malayalam']
lst1=[]
for i in lst:
     if i[0]==i[-1]:
         lst1.append(i)
print(lst1)
#when case sensitive not a problem
#if i[0].upper==i[-1].upper:

#find the largest pallidrone number range using list
#lst=[]
# start=int(input('enter the start number :'))
# end=int(input('enter the end number :'))
# for i in range(start,end+1):
#     temp=i
#     rev=0
#     while temp>0:
#         num1=temp%10
#         rev=(rev*10)+num1
#         temp//=10
#     if rev==i:
#         lst.append(i)
# print(lst[-1])

#insert function
# lst=[1,2,3,4,5,6]
# lst.insert(1,10)
# print(lst)

#remove fun
#lst=[1,2,3,4,5,6]
# lst.remove(5)
# print(lst)

#pop
# lst.pop(1)
# print(lst)

#sort fun
# lst.sort()   #assending order
# print(lst)

# lst.sort(reverse=True)
# print(lst)

#list slicing   #start:end:step
lst=[6,2,3,4,5,6,7,8,9,10]
print(lst[1:6])

#print(lst[6:8])

#print(lst[1:10:3])

# text='powerbi'
      #print(text[0])

# print(text[1:3])

# print(text[1:5:2])





#pallindron no nearest number   #when nearest no while true use
# num=int(input('enter the number :'))
# while True:
#     temp=num
#     rev=0
#     while temp>0:
#         num1=temp%10
#         rev=(rev*10)+num1
#         temp//=10
#     if rev==num:
#         print(num)
#         break
#     num+=1

#pallindron in slicing

# num=(input("enter the number :"))
# if num==num[::-1]:
#     print('pallindrom')
# else:
#     print('not pallindrom')
#-----------OR------------------

# num=int(input('enter the number :'))
# while True:
#     if str(num)==str(num)[::-1]:
#         print(num)
#         break
#     num+=1

# #find largest word
# lst=['python','sql','power bi','excel']
# largest=lst[0]
# for i in lst:
#     if len(i)>=len(largest):
#         largest=i
# print(f'largest string is :{largest}')

#emp name,age,location,prof,salary #5 emp
# lst=[['anu',23,'kochi','business',5000],
#       ['arjun',25,'kannur','analyst',1000],
#       ['karthika',27,'kozhikod','Eng',3000],
#       ['sandeep',25,'tvk','sales',1000],
#       ['vishnu',24,'trissur','Arch',1500]]

# for i in lst:
#     if i[1]> 25:
#      print(i)
# for i in lst:
#     age=i[1]
#     if age> 25:
#         print(i[:2])

#print sum of all emp salaries
# total=0
# for i in lst:
#     total=total+i[4]
# print(total)


