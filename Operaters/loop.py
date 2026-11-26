 # while

 # hello world ----------- 5 times

# i=1
# while i<=5 :
#     print("hello world")
#     i=i+1

# 1 2 3 4 5 6 7 8 9 10

# i=1
# while i<=10 :
#      print(i)
#      i+=1

# 1 3 5 7 9 11 13

# i=1
# while i<=13 :
#       print(i)
#       i+=2

# 30 25 20 15 10 5

# i=30
# while i>=5 :
#      print(i)
#      i-=5

# 1 2 3 4 5
# upper limit

# upper_limit=int(input("Enter upper limit :"))
# lower_limit=int(input("Enter lower limit :"))
# i=lower_limit
# while i<=upper_limit :
#       print(i)
#       i+=1

# 1*10 =10
# 2*10 = 20

# i= 1
# while i <= 10 :
#        nul_ = i * 10
#        print(f"{i} * 10 = {nul_}")
#        i += 1

# 1 to 10 even numbers
#  2 4 6 8 10

# i=2
# while i<=10 :
#       print(i)
#       i+=2
# upper_limit = int(input("Enter upper limit :"))
# lower_limit = int(input("Enter lower limit :"))
# i=lower_limit
# while i<=upper_limit :
#        if i%2==0:
#         print(i)
#        i+=1

# upper_limit = int(input("Enter upper limit :"))
# lower_limit = int(input("Enter lower limit :"))
# i=lower_limit
# while i<=upper_limit:
#        if i%2==0:
#            print(f"{i} - even")
#        else:
#            print(f"{i} - odd")
#        i+=1

# find sum of first N numbers  1 2 3 4 5

#
# i=1
# total=0
# while i<=5:
#         total = total + i
#         i+=1
# print(total)

# find the sum of first 5 digit

# upper_limit = int(input("enter upper limit:"))
# i=1
# total=0
# while i<=upper_limit:
#       total=total+i
#       i+=1
# print(f'the sum of first {i-1} digit is {total}')

# find the sum of first N even numbers
# upper_limit = int(input("Enter upper limit:"))
# i=1
# total = 0
# while i<=upper_limit:
#       if i%2==0:
#         total=total+i
#       i+=1
# print(total)

# find first n even and odd number sum
# even number sum # 2 4 6 8
# odd number sum # 1 3 5 7 9
#
# upper=int(input("Enter the upper:"))
# i=1
# # even_sum=0
# # odd_sum=0
# # while i<=upper:
# #   if i%2==0:
# #      even_sum+=i
# #   else:
# #      odd_sum+=i
# #      i+=1
# # print(f"the sum of even number {even_sum}")
# # print(f"the sum of odd number {odd_sum}")
# #
# # write a pgm to find factorial of given number
# upper=int(input("enter the upper limit:"))
# i=1
# fact=1
# while i<=upper:
#        fact=fact*i
#        i+=1
# print(fact)
# -----------------------------------------
# # 256 6 2 5
# num=int(input("Enter a number :"))
# while num>0:
#       num1 = num%10
#       print(num1)
#       num = num//10

# find the sum of 256
# num=int(input("enter a number:"))
# total=0
# while num>0:
#       num1=num%10
#       total=total+num1
#       num=num//10
# print(total)
# ----------------------------------------------------------

# write a pgm to reverse no 465
# num=int(input("enter a number :"))   #465 ,
# rev=0  #5 , # 56 ,# 564
# while num>0:  #465>0 ,  # 46>0 , #4>0
#       num1=num%10  #456%10 =5  #46%10=6
#       rev=(rev*10)+num1  # 0*10+5=15, # 5*10=50+6 = 56
#       num//=10     # 465//10=46   #  46//10=4 # 4//10=0
# print(rev)
#  ------------------------------OR------------------------------------
# num=int(input("enter a number :"))
# while num>0:
#       num1=num%10
#       print(num1,end='')
#       num//=10

# armstrong
# armstrong number 153---3 digit (1*3,5*3,3*3)
# num=int(input("Enter a number :"))
# temp=num
# total=0
# while num>0:
#      num1=num%10
#      total=total+num1**3
#      num//=10
# if total==temp:
#      print('the given number is armstrong .')
# else:
#      print('the given number is not armstrong .')

# harshad method # 18 (1+8=9) 18%9
# num=int(input("enter a number:"))
# temp=num
# total=0
# while num>0:
#       num1=num%10
#       total=total+num1
#       num//=10
# print(total)
# if temp%total==0:
#       print('the given number is harshad .')
# else:
#       print('the given number is not harshad .')

# perfect number  #6 (1 2 3 )
# num=int(input('enter a number:'))
# i=1
# total=0
# while i<num:
#      if num%i==0:
#        total=total+i
#       i+=1
# if num==total:
#       print('the given number is perfect number')
# else:
#       print('the given number is not perfect number')

# write a pgm to find sum of first N numbers
# i=1
# total=0
# while i<=5:
#       total=total+i
#       i+=1
# print(total)

# write a pgm to find prime value or not # 2 3 5 7 11
# num=int(input('enter a number:'))
# i=1
# count=0
# while i<=num:
#       if num%i==0:
#           count=count+1
#           print(i)
#       i+=1
# if count==2:
#       print('the given number is prime value')
# else:
#       print('the given number is not a prime value')


# i=1
# while i<=5:
#       print("*" * i)
#       i=i+1

# i=5
# while i>=1:
#       print("*" * i)
#       i-=1

#1 to 10 range even numbers sum using while loop
# i=1
# sum=0
# while i<=10:
#     if i%2==0:
#         sum=sum+i
#         print(i)
#     i+=1
#
#num 1456 using while and for loop
# num=int(input('enter a number:'))
# while num>0:
#     digit=num%10
#     print(digit)
#     num//=10

#for loop
# for i in range(1,5):
#     digit=num%10
#     print(digit)
#     num//=10






