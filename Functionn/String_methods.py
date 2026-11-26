











#malayalam #(Duplicates read)
#m:2
#a:4
#l=2
#y=1

#most repeating character print
# text=(input("enter your text :"))
# largest=0
# char=''   #empty string use (char ")
# for i in text:
#     if text.count(i)>largest:
#         largest=text.count(i)
#         char=i
# print(largest)
# print(char)
# print(f'most repeated character from {text} is {char}')

# number nearest to prime number
# num=int(input('enter a number :'))
# while True:
#     count=0
#     for i in range(1,num//2+1):
#         if num%i==0:
#             count=count+1
#     if count==1:
#         print(num)
#         break
#     num+=1

#nearest number in armstrong
# num=int(input('enter a number :'))
# while True:
#     temp=num
#     total=0
#     while temp>0:
#         digit=temp%10
#         total=total+digit**3
#         temp//=10
#     if total==num:
#         print(num)
#         break
#     num+=1

# num=int(input('enter a number :'))
# while True:
#     temp=num
#     total=0
#     while temp>0:
#         digit=temp%10
#         total=total+digit
#         temp//=10
#     if num%total==0:
#         print(num)
#         break
#     num+=1

#perfect number
# num=int(input('enter a number :'))
# while True:
#         total= 0
#         for i in range(1, num):
#             if num % i == 0:
#                 total+= i
#         if total== num:
#             print(num)
#             break
#
#         num += 1

#neon number
        #break
   # num+=1

#duck number
# num = int(input("Enter a number: "))
#
# while True:
#     if '0' in str(num) and str(num)[0] != '0':
#         print(num)
#         break
#
#     num += 1

#spy number
# num = int(input("Enter a number: "))
# while True:
#     temp = num
#     s = 0
#     p = 1
#
#     while temp > 0:
#         d = temp % 10
#         s += d
#         p *= d
#         temp //= 10
#
#     if s == p:
#         print(num)
#         break
#
#     num += 1

#pallindrome
# num = int(input("Enter a number: "))
# while True:
#     if str(num) == str(num)[::-1]:
#         print(num)
#         break
#     num += 1

#happy number
# num = int(input("Enter a number: "))
#
# while True:
#     temp = num
#
#     while temp > 9:
#         s = 0
#         while temp > 0:
#             d = temp % 10
#             s += d * d
#             temp //= 10
#         temp = s
#
#     if temp == 1:
#         print(num)
#         break
#
#     num += 1

 #sad number
# num = int(input("Enter a number: "))
#
# while True:
#     temp = num
#
#     while temp > 9:
#         s = 0
#         while temp > 0:
#             d = temp % 10
#             s += d * d
#             temp //= 10
#         temp = s
#
#     if temp != 1:
#         print(num)
#         break
#
#     num += 1

#Abadunt nu
# num = int(input("Enter a number: "))
#
# while True:
#     s = 0
#
#     for i in range(1, num):
#         if num % i == 0:
#             s += i
#
#     if s > num:
#         print(num)
#         break
#
#     num += 1

#disarium number
# num = int(input("Enter a number: "))
#
# while True:
#     temp = num
#     total = 0
#     p = len(str(num))
#
#     while temp > 0:
#         d = temp % 10
#         total += d ** p
#         p -= 1
#         temp //= 10
#
#     if total == num:
#         print(num)
#         break
#
#     num += 1
#
# #magic number
# num = int(input("Enter a number: "))
#
# while True:
#      temp = num
# #
#      while temp > 9:
#          s = 0
#          while temp > 0:
#              d = temp % 10
#              s += d
#              temp //= 10
#          temp = s
#
#      if temp == 1:
#          print(num)
#          break
     #num += 1

#most repeating items in list
# lst = ["apple", "banana", "apple", "mango", "banana", "apple"]
# largest = 0
# item = ""
# for i in lst:
#     if lst.count(i) > largest:
#         largest = lst.count(i)
#         item = i
#
# print(largest)
# print(item)
# print(f"Most repeated element is {item}")
#

#list element repeating
# lst = ["apple", "banana", "apple", "mango", "banana", "apple"]
#
# for i in set(lst):
#     print(i,  lst.count(i))


#[101,23,4,8,8,5,3]   #input
#[1,3,4,8,8,5,3]    #output print
# lst=[101,23,4,8,8,5,3]
# lst1=[]
# for i in lst:
#     lst1.append(i%10)
# print(lst1)

#reverse order print  #slicing
# lst=['python','sql','eda','power bi','excel']
# lst1=[]
# for i in lst:
#     lst1.append(i[::-1])
# print(lst1)





