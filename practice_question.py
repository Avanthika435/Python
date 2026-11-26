#1 Leap year
# year=int(input("enter the year:"))
# if year%400==0:
#       print("Leap year")
# elif year%4==0 and year % 100!=0:
#       print(" leap year")
# else:
#       print("it is not a leap year")

#2 Find second largest number
# num1=int(input('enter first number:'))
# num2=int(input('enter second number:'))
# num3=int(input('enter third number:'))
# if (num1>num2 and num1<num3)or(num1>num3 and num1<num2):
#     print('second largest=',num1)
# elif (num2>num1 and num2<num3) or (num2>num3 and num2<num1):
#     print('second largest=',num2)
# else:
#     print('second largest=',num3)


# #3 Grade calculation
# Mark=int(input("enter the number:"))
# if Mark>=90:
#        print('Grade A')
#        print('Eligible for scholarship')
# elif Mark>=75:
#        print('Grade B')
#        print('Not eligible for scholarship')
# elif Mark>=50:
#        print('Grade C')
#        print('Not eligible for scholarship')
# elif Mark>=40:
#        print('Grade D')
#        print('Not eligible for scholarship')
# else:
#        print('fail')
#        print('Not eligible for scholarship')

#4 Menu driven calculator
# print('1.Addition')
# print('2.Substraction')
# print('3.Multiplication')
# print('4.Division')
# choice=int(input('enter an operation from the meanu:'))
# num1=int(input('enter first number:'))
# num2=int(input('enter second number:'))
# if choice==1:
#       print(f'Addition: {num1+num2}')
# elif choice==2:
#       print(f'Substraction :{num1-num2}:')
# elif choice==3:
#       print(f'Multiplication:{num1*num2}:')
# elif choice==4:
#       print(f'Division:{num1/num2}:')
# else:
#       print('Invalid choice')

#7 Free shipping
# amount=int(input('enter the amount:'))
# member=input('enter customer (preminum/non preminum):')
# if amount>=1000 or member.lower()=='preminum':
#        print('Free shipping ')
# else:
#        print('shipping charges only')

#8 Moive tick price calculator
# age=int(input('enter age:'))
# day=input('enter day (weekday/weekand):')
# if age<12:
#       if day<'weekday':
#           price=100
#       else:
#           price=200
# if age<=59:
#       if day<'weekday':
#           price=200
#       else:
#           price=250
# else:
#      if day<'weeday':
#           price=150
#      else:
#           price=180
# print(f'Ticket price $ {price}')

# username = "admin"
# password = "1234"
#
# attempts = 3
#
# while attempts > 0:
#     u = input("Enter Username: ")
#
#     if u == username:
#         p = input("Enter Password: ")
#
#         if p == password:
#             print("Login Successful")
#             break
#         else:
#             print("Invalid Password")
#     else:
#         print("Invalid Username")
#
#     attempts -= 1
#
# if attempts == 0:
#     print("Account Locked")
#


# a = int(input("Enter first side: "))
# b = int(input("Enter second side: "))
# c = int(input("Enter third side: "))
#
# if a == b == c:
#     print("Equilateral Triangle")
# elif a == b or b == c or a == c:
#     print("Isosceles Triangle")
# else:
#     print("Scalene Triangle")

# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
# c = int(input("Enter c: "))
#
# d = b ** 2 - 4 * a * c
#
# if d > 0:
#     print("Real and Distinct Roots")
# elif d == 0:
#     print("Real and Equal Roots")
# else:
#     print("Imaginary Roots")

# num = input("Enter a number: ")
#
# if num[0] != '0' and '0' in num:
#     print("Duck Number")
# else:
#     print("Not a Duck Number")

# num = int(input("Enter a number: "))
#
# temp = num
# sum_digits = 0
# product = 1
#
# while temp > 0:
#     digit = temp % 10
#     sum_digits += digit
#     product *= digit
#     temp //= 10
#
# if sum_digits == product:
#     print("Spy Number")
# else:
#     print("Not a Spy Number")

# num = input("Enter a number: ")
#
# total = 0
#
# for i in range(len(num)):
#     total += int(num[i]) ** (i + 1)
#
# if total == int(num):
#     print("Disarium Number")
# else:
#     print("Not a Disarium Number")

# num = int(input("Enter a number: "))
#
# temp = num
# sum_digits = 0
#
# while temp > 0:
#     digit = temp % 10
#     sum_digits += digit
#     temp //= 10
#
# if num % sum_digits == 0:
#     print("Harshad Number")
# else:
#     print("Not a Harshad Number")
#
# num = int(input("Enter a number: "))
#
# power = len(str(num))
# temp = num
# total = 0
#
# while temp > 0:
#     digit = temp % 10
#     total += digit ** power
#     temp //= 10
#
# if total == num:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")