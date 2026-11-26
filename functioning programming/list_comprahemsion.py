#list comprahension

#3 method
## add a range of elements into a list
## add a range of elements into a list based on one condition
## add a range of elements into a list based on more that one condition

#-- method 1
#var_name=[expression range]---[print range
# lst=[i for i in range(1,11)]
# print(lst)
#
# #=============Or==============
# lst=[]
# for i in range(1,11):
#     lst.append(i)
# print(lst)

#---method 3
#var_name=[expression range condition]
#find the even number
# lst=[i for i in range(1,11) if i%2==0]
# print(lst)
#
# #===========Or========================
# lst=[]
# for i in range(1,11):
#     if i%2==0:
#         lst.append(i)
# print(lst)

#list 1 to 50 even numbers cube
# lst=[i**3 for i in  range(1,51) if i%2==0]
# print(lst)
#
# #list 1 to 50 elements odd number
# lst=[i**2 for i in range(1,51) if i%2!=0]
# print(lst)

# 1 to 10 even numbers
# lst=[i for i in range (1,11) if i%2==0]
# print(sum(lst))
#
# #i to 10 odd numbers
# lst=[i for i in range (1,11) if i%2!=0]
# print(sum(lst))

#text ='python' find the vowel count
# text='python'
# lst=[i for i in text if i in 'aeiouAEIOU']
# print(len(lst))
#--------------------------------------------------
# text='python'
# vowels=[]
# for char in text:
#     if char in 'aeiouAEIOU':
#         vowels.append(char)
# print(vowels)

#1 to 30 range divisible by 2 and 3
# lst=[i for i in range(1,31) if i%2==0 and i%5==0]
# print(lst)

#------------------------------------------------------------------------------------#
#= method 3
#variable_name=[expression1 if condition else expression2 range]

# 1 to 10 even numbers square odd numbers cube
# lst=[i**2 if i%2==0 else i**3 for i in range(1,11)]
#print(lst)

#1 to 30 range of elements
#1 to 10 small
#11 to 20 medium
#21 to 30 large
# lst=[(i,'small')if 1<=i <=10 else(i,'medium')if 11<=i <=20 else (i,'large') for i in range (1,31)]
# print(lst)