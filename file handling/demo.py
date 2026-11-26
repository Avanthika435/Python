#file handling 3 operaers
#1 read ------'r'
#2 write -------'w'
#3 appennd -------'

#syntax
#variablename=open(file_path,'r')
# data=open('test','r')
# for i in data:
#     print(i)

# data=open('C:/Users/AVANTHIKA/PycharmProjects/PythonProject/file handling/test','r')
# for i in data:
#     print(i)

# data=open('numbers','r')
# list=[]
# for i in data:
#     list.append(i.rstrip('\n'))
# print(list)

# data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\numbers')
# for i in data:
#     print(i)

#split the word by word
# data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\test')
# dic={}
# for i in data:
#     word=i.split()
#     for j in word:
#         if j not in dic:
#             dic[j]=1
#         else:
#             dic[j]+=1
# print(dic)

#find age greater than 25 print
# data=open(r'C:\Users\AVANTHIKA\AppData\Local\Packages\5319275A.WhatsAppDesktop_cv1g1gvanyjgm\LocalState\sessions\EB6358073481801A2BEE713269114DBF5244B0BB\transfers\2026-30\sample.txt')
#
# for i in data:
#     word=i.split()
#     age=int(word[3])   # 3 that is position
#     if age>28:
#         print(word[:2])

#list swaping
# lst=[2,4,5,6,10]
# lst[0],lst[-1]=lst[-1],lst[0]
# print(lst)
# #---------------or--------------
# temp=0
# lst[0]=lst[-1]
# lst[-1]=temp
# print(lst)
#largest consequtive(2,4=-2) difference


#dancer,pro,fname,lname,age
# data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\customer.1')
# # for i in data:
# #      word=i.split(',')
# #      if word[4]=='Dancer':
# #          print(word[4],word[1:4])
#
# #2
# #data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\customer.1')
# # for i in data:
# #     word=i.split(',')
# #     age=int(word[3])
# #     if age>50:
# #         print(word[1:5])
#
# #3
# # for i in data:
# #     word=i.split(',')
# #     age=int(word[3])
# #     if age>=25 and age<=40:
# #         print(word[1:5])
#data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\customer.1')
# # for i in data:
# #     word=i.strip().split(',')
# #     if len(word)>5:
# #         if word[5].lower()=='india':
# #            print(word[1:6])
#
# # for i in data:
# #     word=i.strip().split(',')
# #     age=int(word[3])
# #     if age>50:
# #         if len(word)>5:
# #           if word[5].lower()=='india':
# #             print(word[1:6])
#
# # for i in data:
# #      word=i.strip().split(',')
# #      if len (word)>5:
# #          if word[5].lower()=='india':
# #              if word[4]=='Dancer':
# #                  print(word[1:6])
#
# # for i in data:
# #     word=i.split(',')
# #     if word[4]=='Pilot':
# #         print(word[1:5])
#
# # for i in data:
# #     word=i.split(',')
# #     age=int(word[3])
# #     if age>40:
# #         if word[4]=='Pilot':
# #             print(word[1:5])
#
# # for i in data:
# #     word=i.strip().split(',')
# #     if word[5]=='us':
# #         print(word[5],word[1:4])
#
# # for i in data:
# #     word=i.strip().split(',')
# #     age=int(word[3])
# #     if age>50:
# #         if word[5]=='uk':
# #             print(word[5],word[1:4])
# # dic={}
# # for i in data:
# #     word=i.split(',')
# #     prof=word[4]
# #     if prof not in dic:
# #         dic[prof]=1
# #     else:
# #         dic[prof]+=1
# #
# # print(dic)
#
# #dic={}
# # for i in data:
# #     word=i.strip().split(',')
# #     if len (word)>5:
# #         location=word[5]
# #     if location not in dic:
# #         dic[location]=1
# #     else:
# #         dic[location]+=1
# # print(dic)
#
# # dic={}
# # for i in data:
# #     word=i.split(',')
# #     age=word[3]
# #     if age not in dic:
# #         dic[age]=1
# #     else:
# #         dic[age]+=1
# #
# # print(dic)
#
# #write
# data=open('textfile','w')
# data.write('Data analyst\n')
# data.write('Data enginering\n')

#create a mannual file1 and write another file2 and read in file2
# data=open('file1','r')
# data1=open('file2','w')
# for i in data:
#     data1.write(i)

#read in a file1 and write another file find the count the location of county dont read in consol
# data=open(r'C:\Users\AVANTHIKA\PycharmProjects\PythonProject\file handling\customer.1')
# data1=open('C:/Users/AVANTHIKA/PycharmProjects/PythonProject/file handling/customer.1_final.txt','w')
# dic={}
# for i in data:
#     word=i.strip().split(',')
#     location=word[-1]
#     if location not in dic:
#         dic[location]=1
#     else:
#         dic[location]+=1
#
# for j in dic:
#     data1.write(f'{j}: {dic[j]}\n')

#add a value append
# data=open('file1','a')
# data.write('\n11')

#find the largest no and find the index
# lst=[2,4,5,6,18,20,15,3,40,5]
# largest=lst[0]
# index=0
# for i in range(len(lst)):
#     if lst[i]>largest:
#         largest=lst[i]
#         index=i
#
# print(index)






