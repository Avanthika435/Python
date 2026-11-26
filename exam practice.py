#sum of digit
# num=int(input('enter a number :'))
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit
#     num//=10
# print(sum)
from unicodedata import digit

#odd or even
#num=int(input('enter a number :'))
# if num%2==0:
#     print('even')
# else:
#     print('odd')
#sum of odd and even
# upper=int(input('enter the number :'))
# i=1
# even_sum=0
# odd_sum=0
# while i<=upper:
#     if 1%2==0:
#         even_sum+=1
#     else:
#         odd_sum+=1
#         i+=1
# print(f'sum of even {even_sum}')

#reverse method
# num=int(input('enter a number :'))
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num//=10
# print(rev)

#pallindrome number
# num=int(input('enter the number:'))
# temp=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num//=10
# if temp==rev:
#     print('pallindrom')
# else:
#     print('not pallindrome')

#armstrong no
# temp=num
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit**3
#     num//=10
# if temp==sum:
#     print('armstrong')
# else:
#     print('not armstrong')

#armstron nearest no 100
# n=100
# while True:
#      temp=n
#      sum=0
#      while temp>0:
#          digit=temp%10
#          sum=sum+digit**3
#          temp//=10
#      if sum==n:
#          print(n)
#          break
#      n+=1

#armstrong in 12between 100 to 200 range
# for i in range(100,201):
#     temp=i
#     sum=0
#     while temp>0:
#         digit=temp%10
#         sum=sum+digit**3
#         temp//=10
#     if sum==i:
#        print(f'armstrong number is {i}')

##prime no in for loop
# count=0
# for i in range(1,num+1):
#    if num%i==0:
#      count=count+1
# if count==2:
#    print('prime')
# else:
#    print('not prime')

##perfect no
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
# if sum==num:
#     print('perfect')
# else:
#     print('not perfect')

##largest no armstrong
#n=int(input('enter a number:'))
# i=1
# largest=0
# while i<=n:
#     num=i
#     temp=num
#     sum=0
#     while num>0:
#       digit=num%10
#       sum=sum+digit**3
#       num//=10
#     if temp==sum:
#       if temp>largest:
#         largest=temp
#     i=i+1
# print(f'the largest number is {largest}')

#for loop
# largest=0
# for i in range(1,n+1):
#     num=i
#     temp=num
#     sum=0
#     while num>0:
#         digit=num%10
#         sum=sum+digit**3
#         num//=10
#     if temp==sum:
#         if temp>largest:
#             largest=temp
#     i+=1
# print(f'largest number is : {largest}')

##second largest no in while loop
# i=1
# largest=0
# second=0
# while i<=n:
#     num=i
#     temp=num
#     sum=0
#     while num>0:
#         digit=num%10
#         sum=sum+digit**3
#         num//=10
#     if temp==sum:
#         if temp>largest:
#           second=largest
#           largest=temp
#         elif temp<largest and temp!=largest:
#             second=temp
#     i+=1
# print(f'second largest no is : {second}')

#prime no
# i=1
# count=0
# while num<=i:
#     if num%i==0:
#         count=count+1
# if count==2:
#     print('prime no')
# else:
#     print('not prime')
#     i+=1

#harshad number
# num=int(input('enter a number :'))
# temp=num
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit
#     num//=10
# if temp%sum==0:
#     print('harshad')
# else:
#     print('not harshad')

#largest number'
# n=int(input('enter a number :'))
# i=1
# largest=0
# while i<=n:
#     num=i
#     temp=num
#     sum=0
#     while num>0:
#         digit=num%10
#         sum=sum+digit
#         num//=10
#     if temp%sum==0:
#         if temp>largest:
#             largest=temp
#     i+=1
# print(f'the largest number is {largest}')

#duck number
# num=int(input('enter the number :'))
# while num>0:
#     digit=num%10
#     if digit==0:
#         print('duck number')
#         break
#     num//=10
# else:
#     print('not duck')

#spy number
# num=int(input('enter a number :'))
# temp=num
# sum=0
# product=1
# while num>0:
#     digit=num%10
#     sum=sum+digit
#     product=product*digit
#     num//=10
# if sum==product:
#     print('spy number')
# else:
#     print('not spy number')

#spy number is largest
#n=int(input('enter a number :'))
# i=1
# largest=0
# while i<=n:
#     num=i
#     temp=num
#     sum=0
#     product=1
#     while num>0:
#         digit =num%10
#         sum=sum+digit
#         product=product*digit
#         num//=10
#     if sum==product:
#         if temp>largest:
#             largest=temp
#     i+=1
# print(f'the largest number is {largest}')

# #neon number  (find square)
# num=int(input('enter the number :'))
# square=num*num
# sum=0
# while square>0:
#     digit=num%10
#     sum=sum+digit
#     square//=10
# if sum==num:
#     print('neon')
# else:
#     print('not neon')

#disarium no
# n=int(input("enter a no :"))
# i=1
# largest=0
# second=0
# while i<=n:
#   num=i
#   temp=num
#   sum=0
#   for  j in range(1,num):
#     if num%j==0:
#         sum=sum+j
#   if sum>num:
#     if temp>largest:
#         second=largest
#         largest=temp
#     elif temp>second and temp!=largest:
#         second=temp
#   i+=1
# print("largest number :",largest)
#
# num=int(input("enter a number :"))
# temp=num
# sum=0
# while temp>0:
#     digit=temp%10
#     fact=1
#     for i in range(1,digit+1):
#         fact=fact*i
#     sum=sum+fact
#     temp//=10
# if sum==num:
#     print("sreong")
# else:
#     print("not sreong")

#armstrong number range 200-350(largest)
# i=1
# largest=0
# for i in range(100,200):
#     num=i
#     temp=i
#     sum=0
#     while num>0:
#       digit=num%10
#       sum=sum+digit**3
#       num//=10
#     if temp==sum:
#        if temp>largest:
#           largest=temp
#     i+=1
# print(largest)

#largest no
# num=5134867
# largest=0
# while num>0:
#     digit=num%10
#     if digit>largest:
#         largest=digit
#     num//=10
# print(largest)
#

#happy number
# num=int(input('enter a number :'))
# while num>9:
#     sum=0
#     while num>0:
#         digit=num%10
#         sum=sum+digit
#         num//=10
#     num=sum
# if num==1:
#     print('happy no')
# else:
#     print('not happy')

#in between range
#nearest number

#range condition (lower<upper-1)
# #number every no split
#(num>0 ,num!=0)
#infinit loop (true)

#print the squrare of all number
# num=int(input('enter a number :'))
# i=1
# while i<num:
#      print(i**2)
#      i+=1

#print first 10 multi of n
# num=int(input('enter the number :'))
# i=1
# #while i<=10:
# for i in range(1,11):
#     print(i*num)
#     i+=1

#fac of the number
# num=int(input('enter a number :'))
# i=1
# while i<=num:
#      print(i*i)
# #
#      i+=1

#armstrong no
# num=153
# temp=num
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit**3
#     num//=10
# if temp==sum:
#     print('armstrong')
# else:
#     print('not armstrong')

#prime no
# i=1
# num=int(input('enter a number:'))
# count=0
# while i<=num:
#     if num%i==0:
#         count=count+1
#     i+=1
# if count==2:
#     print('prime no')
# else:
#     print('not prime')

#find the  largest odd no
# def largest_odd():
# #num=[12,7,25,18,9]
# largest=0
# for i in num:
#     if i%2!=0:
#         if i>largest:
#             largest=i
# #print(largest)
#         return largest

# def largest(start,end):
#    #
#     largest=-1
#     for i in range(start,end+1):
#         if i%2!=0:
#             if i>largest:
#                 largest=i
#     return largest
# print(largest(10,20))

#largest even number using fun
# def largest():
#     start=int(input('enter a number :'))
#     end=int(input('enter a number :'))
#     largest=-1
#     for i in range(start,end+1):
#         if i%2==0:
#             if i>largest:
#                 largest=i
#     return largest
# print(largest())

#second largest odd number using fun
# def second_largest():
#     start=int(input('enter a number :'))
#     end=int(input('enter another number :'))
#     largest=-1
#     second=-1
#     for i in range(start,end+1):
#         if i%2!=0:
#             if i>largest:
#                 second=largest
#                 largest=i
#             elif i>second:
#                 second=i
#     return second
# print(second_largest())


#create a loop [2,4,6,8,10]
# for i in range(2,11,2):
#       print(i)

#1000 above 10%
#500 above 5%
# num=int(input('enter a number :'))
#
# if num>=1000:
#     dis=1000*(10/100)
#     print(dis)
# elif num>=500:
#     dis=500*(5/100)
#     print(dis)
# else:
#     print("no discount")

#number swaping
# a=10
# b=20
# print('before swaping',a,b)
# a,b=b,a
# print('after swaping',a,b)

# a=15
# b=8
# if a<b:
#     a,b=b,a
# print(a,b)

#swapping a is greater than b
# a=20
# b=10
# if a>b:
#     a,b=b,a
# print(a,b)
#------------------------------------------------------#
#DIC
# student={
#     'name':'anu',
#     'age':20,
#     'place':'trvm'
# }
#
# print(student)

#prive even numbers,count how many even numbers,print count
# lst=[10,25,8,41,30,17]
# count=0
# for i in lst:
#     if i%2==0:
#         print(i)
#         count=count+1
# print('total even numbers:',count)

#use for loop print largest number in a list
# lst=[12,45,7,89,34,67]
# largest=0
# for i in lst:
#     if i>largest:
#         largest=i
#     print(i)
# print('largest number is :',largest)

#first elements,last element,lrn of the list
# lst=[45,67,89,34,90]
# print('first elements :',lst[0])
# print('last elements :',lst[-1])
# print('length :',len(lst))

# fruits=['apple','mango','orange','grapes']
# for fruits in fruits:
#     print(fruits)

# num=[10,20,30,40,50]
# sum=0
# for i in num:
#     sum=sum+i
# print(sum)

#lst=[10,25,30,47,50,61,80]
# for i in lst:
#     if i%2==0:
#      print(i)

#odd no
# count=0
# for i in lst:
#     if i%2!=0:
#         print(i)
#         count=count+1
# print('odd numbers :',count)

#print only even no and also print even numbers 4 at the end
# lst=[10,25,30,47,50,61,80]
# lst1=[]
# count=0
# for i in lst:
#      if i%2==0:
#          print(i)
#          count+=1
#      lst1.append(i)
# print(lst1)
# print('even numbers :',count)

#change 20 to 300 update a lst
#lst=[20,10,30,40,50]
# lst[2]=30
# print(lst)

# largest=0
# for i in lst:
#     i>largest
#     largest=i
# print('largest number :',largest)

# lst=[30,7,56,9,67]
# for i in range(len(lst)-1,-1,-1):
#     print(lst[i])

#print only the number greater than 30
#lst=[12,45,8,67,23,90]
# count=0
# for i in lst:
#     if i>=30:
#         print(i)
#         count+=1
# print('count :',count)

# smallest=lst[0]
# for i in lst:
#     if i<smallest:
#         smallest=i
#     print(i)
# print('smallest :',smallest)

# largest=lst[0]
# second_largest=lst[0]
# for i in lst:
#     if i>largest:
#         second_largest=largest
#         largest=i
#     elif i>second_largest and i!=largest:
#         second_largest=i
#     print(i)
# print('second_largest :',second_largest)

#find the sum of even no
# lst=[12,45,8,67,23,90]
# sum=0
# for i in lst:
#     if i%2==0:
#         print(i)
#         sum=sum+i
# print('sum of even numners:',sum)

#count pos and neg no
# lst=[10,-5,20,-8,0,15,-2]
# positive=0
# negative=0
# for i in lst:
#     if i>0:
#         positive=positive+1
#     elif i<0:
#         negative=negative+1
# print('positive',positive)
# print('negative',negative)

#print 456 extend
# lst=[1,2,3]
# lst.extend([4,5,6])
# print(lst)

#insert 30 between 20 and 40
# lst=[10,20,40,50]
# lst.insert(2,30)
# print(lst)
#
#

#remove 15 using pop print update lst
lst=[5,10,15,20,25]
lst.pop(2)
print(lst)

# 1. Print all the elements using a for loop.
# 2. Find the largest number (without using max()).
# 3. Find the smallest number (without using min()).
# 4. Find the sum of all elements (without using sum()).
# 5. Count the even numbers.
# 6. Count the odd numbers.
# 7. Count the positive numbers.
# 8. Count the negative numbers.
# 9. Count how many times 12 appears.
# 10. Print only the numbers greater than 20.
# 11. Create a new list containing only the even numbers.
# 12. Create a new list containing only the odd numbers.
# 13. Reverse the list using slicing.
# 14. Add 100 using append().
# 15. Insert 50 at index 2.
# 16. Remove 67 using remove().
# 17. Remove the last element using pop().
# 18. Sort the list in ascending order.
# 19. Sort the list in descending order.
# 20. Print the final list.
#duplicates store list
# lst=[12,45,8,67,23,90,12,-5,0,34]
# print(lst)
# lst1=[]
# largest=lst[0]
# for i in lst:
#      if i>largest:
#           largest=i
#      lst1.append(largest)
# print(lst1)
# print('largest number is :',largest)

# lst1=[]
# sum=0
# for i in lst:
#     sum=sum+i
#     lst1.append(sum)
# print(lst1)
# print('sum',sum)

# lst1=[]
# smallest=lst[0]
# for i in lst:
#     if i<smallest:
#         smallest=i
#     lst1.append(smallest)
# print(lst1)
# print('smallest is:',smallest)

# num=input("enter number:")
# def vowels(num):
#     count=0
#     for i in num:
#         if i in 'aeiouAEIOU':
#             count=count+1
#     return count
#
# print(vowels(num))

#count the even number usuing fun
#num=int(input('enter a number :'))
# lst=[10,25,30,47,50,61,68]
# def even_numbers(lst):
#     count=0
#     for i in lst:
#         if i%2==0:
#             count=count+1
#     return count
# print(lst)
# print(even_numbers(lst))

#count the odd no usuing fun
# lst=[10,25,30,47,50,61,68]
# def odd_no(lst):
#     count=0
#     for i in lst:
#         if i!=0:
#             count+=1
#     return count
# print(lst)
# print('odd number:',odd_no(lst))

#sum of even no using fun
# lst=[10,25,30,47,50]
# def even_no(lst):
#     sum=0
#     for i in lst:
#         if i%2==0:
#             sum=sum+i
#     return sum
# print(lst)
# print('even_no sum :',even_no(lst))

#positive num
# lst=[-5,10,-2,8,0,7]
# def positive(lst):
#     positive=0
#     count=0
#     for i in lst:
#         if i>0:
#             positive=positive+1
#             count+=1
#     return count
# print(lst)
# print('positive no is :',positive(lst))

#find greatest no
# lst=[12,45,8,63,25]
# def greatest(lst):
#     greatest=0
#     for i in lst:
#         if i>greatest:
#             greatest=i
#     return greatest
# print(lst)
# print('the greatest no is :',greatest(lst))

#wap to find pos,neg,zero using fun
# num=int(input('enter a number :'))
# def check_no(num):
#     if num>0:
#         return 'positive'
#     elif num<0:
#         return 'negative'
#     else:
#         return 'zero'

#prime no using fun
# num=int(input("enter number:"))
# def prime_no(num):
#     count=0
#     for i in range(1,num+1):
#         if num%i==0:
#             count=count+1
#     if count==2:
#         return 'prime'
#     else:
#         return'not prime'
# print(prime_no(num))

#remove vowels
# def remove_vo(s):
#     result=" "
#     for i in s:
#         if i not in 'aeiouAEIOU':
#             result=result+i
#     return result
# print(remove_vo('Hello'))

#write a fun to count how many
# def vow_count(s):
#     count=0
#     for i in s:
#         if i in 'aeiou':
#             count+=1
#         print(i,"=",count)
# vow_count('Education')


#sum of digit of a number using fun
# num=int(input('enter the number:'))
# def sum(num):
#     sum=0
#     while num>0:
#         digit=num%10
#         sum=sum+digit
#         num//=10
#
#     return sum
# print(sum(num))

#count vowels
# num=input('enter the number: ')
# def vowels(num):
#     count=0
#     for i in num:
#         if i in 'aeiouAEIOU':
#             count+=1
#     return count
# print(vowels(num))

#a,b takes two number and return the largest no
# def largest_no(a,b):
#     if a>b:
#         return a
#     else:
#         return b
# print(largest_no(10,20))

#write a fun that returns the no of upper case
# num=input('enter a number :')
# def uppercase(num):
#     count=0
#     for i in num:
#         if i.upper()==i:
#             count+=1
#     return count
# print(uppercase(num))

#reverse a number using fun
# num=input("enter number:")
# def reverse(num):
#     rev=''
#     for i in num:
#         rev=i+rev
#     return rev
# print('reverse number is :',reverse(num))
# #=======================or=======================
# def reverse(num):
#     return num[::-1]
# print('reverse number is :',reverse(num))

#write a fun that takes a string and returns the character that apppears most frequently(largest)
# num=input("enter a character:")
# def char(num):
#     dic={}
#     for i in num:
#         if i in dic:
#             dic[i]+=1
#         else:
#             dic[i]=1
#     largest=0
#     result=''
#     for i in dic:
#         if dic[i]>largest:
#             largest=dic[i]
#             result=i
#     return result
# print(char(num))
#
# #write a string that remove duplicate char from a string and returns
# num=input("enter a character:")
# def char(num):
#     dic={}
#     for i in num:
#         if i not in dic:
#             dic[i]=1
#         else:
#             dic[i]+=1
#     largest=0
#     second_largest=0
#     result=''
#     for i in dic:
#         if dic[i]>largest:
#             second_largest=largest
#             largest=dic[i]
#         elif dic[i]>second_largest and dic[i]!=second_largest:
#             second_largest=dic[i]
#             result=i
#     return result
#
# print(char(num))

# num=int(input("enter a number :"))
# temp=num
# sum=0
# while temp>0:
#     digit=temp%10
#     fact=1
#     for i in range(1,digit+1):
#         fact=fact+1
#     sum=sum+fact
#     temp//=10
# if sum==num:
#     print("sreong")
# else:
#     print("not sreong")


#write a fun that takes a string and return the first char that appreaes only once in a string
#num=input("enter number:")
# def first_char(num):
#     dic={}
#     for i in num:
#         if i in dic:
#             dic[i]+=1
#         else:
#             dic[i]=1
#     for i in num:
#         if dic[i]==1:
#             return i
#
# print(first_char(num))

#find the second largest no in a list
# lst=[10,25,8,45,30]
# def second(lst):
#     largest=0
#     second=0
#     for i in lst:
#         if i>largest:
#             second=largest
#             largest=i
#         elif i>second and i!=largest:
#             second=i
#     return second
# print('second largest no is :',second(lst))

# lst=[10,15,8,7,22,9]
# def count_even(lst):
#     count=0
#     for i in lst:
#         if i%2==0:
#             count+=1
#     return count
# print(count_even(lst))

# def summ_odd(lst):
#     sum=0
#     for i in lst:
#         if i%2!=0:
#             sum=sum+i
#     return sum
# print(summ_odd(lst))

#================DIC=====================================

# lst=[1,2,1,3,2,1]
# dic={}
# for i in lst:
#     if i not in dic:
#         dic[i]=1
#     else:
#         dic[i]+=1
# print(dic)
#create a dic that occur more than once
# lst=[4,2,4,5,2,6,4,5]
# dic={}
# for i in lst:
#     if i not in dic:
#         dic[i]=1
#     else:
#         dic[i]+=1
# dic1={}
# for i in dic:
#     if dic[i]>1:
#         dic1[i]=dic[i]
# print(dic1)

#set
# lst=[2,5,2,8,5,9,8,3]
# s={}
# for i in lst:
#      if i not in s:
#          s[i]=1
#      else:
#          s[i]+=1
# print(s)
# s1={}
# for i in lst:
#     if s[i]==1:
#         s1[i]=s[i]
# print(s1)


#write a pgm to find rev without using slicing
# num=input("enter a number:")
# def reverse(s):
#     rev=" "
#     for i in s:
#         rev=i+rev
#     return rev
# print(reverse(num))

#with using slicing
# num=input("enter a number:")
# print(num[::-1])









































