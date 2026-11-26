#write a function































#1 to 10 prime numbers
# for i in range(1,11): #number assign
#     count=0
#     for j in range(1,i+1):  #prime check
#         if i%j==0:
#             count=count+1
#     if count==2:
#             print(i)

# find amstrong number from a range  (100 to 500)
# def add():
#     start = int(input('enter the start number :'))
#     end=int(input('enter the end number :'))
#     for i in range(start,end+1):
#         num=i
#         total=0
#         while num>0:
#          num1=num%10
#          total=total+num1**3#(digit)
#          num//=10
#         if total==i:
#          print(i)
# add()

# find the largest number using fun
# def largest_armstrong(start,end):
#
#     largest = -1
#     for i in range(start, end + 1):
#         num =i
#         total = 0
#         while num > 0:
#             digit = num % 10
#             total = total + digit ** 3
#             num //= 10
#         if total == i:
#             largest = i
#     if largest == -1:
#         print("No Armstrong number found")
#     else:
#         print("Largest Armstrong number is:", largest)
#
# largest_armstrong(100,500)


# def add():
#     start=int(input('enter the start number :'))
#     end=int(input('enter the end number :'))
#     for i in range(start,end+1):
#         temp=i
#         digit=len(str(i))
#         total=0
#         for j in range(digit):
#          num1=temp%10
#          total=total+num1**digit
#          temp//=10
#     if total==i:
#          print(i)
#     add()

 # find rage in between harshad number
# def add():
#     start = int(input('enter the start number :'))
#     end=int(input('enter the end number :'))
#     for i in range (start,end+1):
#      temp=i
#      total=0
#      while temp>0:
#          num1=temp%10
#          total=total+num1
#          temp//=10
#      if i%total==0:
#          print(i)
# add()

# def largest():
#     start = int(input('enter the start number :'))
#     end=int(input('enter the end number :'))
#     largest = -1
#     for i in range (start,end+1):
#         temp=i
#         total=0
#         while temp>0:
#          digit=temp%10
#          total=total+digit
#          temp//=10
#          if i%total==0:
#             largest=i
#     if largest == -1:
#        print('no harshad number found')
#     else:
#       print('largest harshad number is:',largest)
# largest()


# neon number
# def neon(start,end):
#     # start = int(input('enter the start number :'))
#     # end=int(input('enter the end number :'))
#     for i in range (start,end+1):
#         square=i*i
#         total=0
#         while square>0:
#               digit=square%10
#               total=total+digit
#               square//=10
#         if total==i:
#               print(i)
# neon(0,100)


# def largest_neon():
#     start = int(input("Enter the start number: "))
#     end = int(input("Enter the end number: "))
#     largest = -1
#     for i in range(start, end + 1):
#         square = i * i
#         total = 0
#         while square > 0:
#             digit = square % 10
#             total = total + digit
#             square //= 10
#         if total == i:
#             largest = i
#     if largest == -1:
#         print("No Neon number found")
#     else:
#         print("Largest Neon number is:", largest)
#
# largest_neon()

#Spy number
# def spy(start,end):
#     #start = int(input("Enter the start number: "))
#     #end = int(input("Enter the end number: "))
#     for i in range(start, end + 1):
#         temp = i
#         total = 0
#         product = 1
#         while temp > 0:
#             digit = temp % 10
#             total = total + digit
#             product = product * digit
#             temp //= 10
#
#         if total == product:
#             print(i)
# spy(100,500)

#largest number
# def largest_spy(start,end):
#     #start = int(input("Enter the start number: "))
#     #end = int(input("Enter the end number: "))
#     largest = -1
#     for i in range(start, end + 1):
#         temp = i
#         total = 0
#         product = 1
#         while temp > 0:
#             digit = temp % 10
#             total = total + digit
#             product = product * digit
#             temp //= 10
#         if total == product:
#             largest = i
#     if largest == -1:
#         print("No Spy number found")
#     else:
#         print("Largest Spy number is:", largest)
# largest_spy(100,500)
#duck number
# def duck():
#     start = int(input("Enter the start number: "))
#     end = int(input("Enter the end number: "))
#     for i in range(start, end + 1):
#         temp = i
#         found = 0
#         while temp > 0:
#             digit = temp % 10
#             if digit == 0:
#                 found = 1
#                 break
#             temp //= 10
#         if found == 1:
#             print(i)
# duck()

#Largest number
# def largest_duck(start,end):
#     #start = int(input("Enter the start number: "))
#     #end = int(input("Enter the end number: "))
#     largest= -1
#     for i in range(start, end + 1):
#         temp=i
#         found=0
#         while temp > 0:
#             digit = temp % 10
#             if digit == 0:
#                found = 1
#                break
#             temp //= 10
#         if found == 1:
#             largest=i
#     if largest==-1:
#         print(' no duck number is found',largest)
#     else:
#         print('largest duck number is',largest)
# largest_duck(100,122)


#prime number
# num = int(input("Enter a number: "))
# count = 0
# for i in range(1, num + 1):
#     if num % i == 0:
#         count = count + 1
# if count == 2:
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

# perfect number
# num = int(input("Enter a number: "))
# total = 0
# for i in range(1, num):
#     if num % i == 0:
#         total = total + i
# if total == num:
#     print("Perfect Number")
# else:
#     print("Not a Perfect Number")

 #Abundant number
# num = int(input("Enter a number: "))
# total = 0
# for i in range(1, num):
#     if num % i == 0:
#         total = total + i
# if total > num:
#     print("Abundant Number")
# else:
#     print("Not an Abundant Number")

#sad number

# num = int(input("Enter a number: "))
# while num != 1 and num != 4:
#     total = 0
#     while num > 0:
#         digit = num % 10
#         total = total + digit**2
#         num = num // 10
#     num = total
# if num == 4:
#     print("Sad Number")
# else:
#     print("Not a Sad Number")

# def add(num1,num2):
#     num3=num1+num2
#     return num3
#
#
# def multi(num1,num2):
#     num3=num1*num2
#     return num3

# print(multi(1,2))

#largest prime number
# def largest():
#     start = int(input('enter start value: '))
#     end = int(input('enter end value: '))
#     largest = 0
#     for i in range(start,end+1) :
#        count = 0
#        for j in range(1,i+1):
#         if i%j == 0:
#          count+=1
#        if count ==2:
#          if i>largest:
#           largest = i
#     print (largest)
# largest()

