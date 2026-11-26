# rows and columns
#
# 1 1 1
# 2 2 2
# 3 3 3
# for i in range(1,4):        #i=rows
#     for j in range(1,4):
#          print(i, end=' ')
#     print()


# 1 2 3 4 5
# for i in range(1,10):
#      for j in range(1,6):
#          print(j,end=' ')
#      print()

# 5 5 5 5
# 4 4 4 4
# 3 3 3 3
# 2 2 2 2
# 1 1 1 1
# for i in range(5,0 , -1):
#      for j in range(1,5):
#          print(i ,end=' ')
#      print()
#
# 5 4 3 2 1
# 5 4 3 2 1
# 5 4 3 2 1
# 5 4 3 2 1
# 5 4 3 2 1
# for i in range(5):
#      for j in range(5,0,-1):
#          print(j ,end=' ')
#      print()

# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# for i in range(1,6):
#      for j in range(1, i+1):
#          print(j,end=' ')
#      print()

# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
# for i in range(1,6):
#      for j in range(1,i+1):
#          print(i ,end=' ')
#      print()
#
       # OR
#
# for i in range(1,6):
#      print(str(i)*i)

# * * * * *
# for i in range(1,6):
#      print(' *'* 5)

# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1
# for i in range(5,0,-1):
#        for j in range(1,i+1):
#            print(j,end=' ')
#        print()

# 5 5 5 5 5
# 4 4 4 4
# 3 3 3
# 2 2
# 1
# for i in range(5,0,-1):
#     for j in range(1 ,i+1):
#         print(i,end=' ')
#     print()

#print Even numbers pattern
# 2
# 2 4
# 2 4 6
# 2 4 6 8
#2 4 6 8 10
# for i in range(1,6):
#        for j in range(1,i+1):
#            print(j * 2,end=' ')
#        print()

#Print odd number pattern
# 1
# 1 3
# 1 3 5
# 1 3 5 7
# 1 3 5 7 9
# for i in range(1,6):
#      for j in range(1,i+1):
#          print(j *2 -1, end=' ')
#      print()

#print Multiplication pattern
# 1
# 2 4
# 3 6 9
# 4 8 12 16
# 5 10 15 20 25
# for i in range(1,6):
#      for j in range(1,i+1):
#          print(i*j, end=' ')
#      print()

#print floyd triangle (continuous Number pattern)
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15
# num=1
# for i in range(1,6):
#      for j in range(1,i+1):
#          print(num,end=' ')
#          num+=1
#      print()

#print continuous even number pattern
# 2
# 4 6
# 8 10 12
# 14 16 18 20
# 22 24 26 28 30
# num=2
# for i in range(1,6):
#      for j in range(1,i+1,):
#          print(num,end=' ')
#          num+=2
#      print()

# 15 14 13 12 11
# 10 9 8 7
# 6 5 4
# 3 2
# 1
# num=15# ---------------
# for i in range(6,0,-1):
#      for j in range(1,i+1):
#          print(num,end=' ')
#          num-=1
#      print()
# print factorial pattern
# # 1
# # 2 2
# # 6 6 6
# # 24 24 24 24
# # 120 120 120 120 120
# fact = 1
# for i in range(1,6):
#       fact = i * i
#       for j in range(1,i+1):
#           print(fact,end=' ')
#       print()
#
# #
# #print square number pattern
# # 1
# # 4 4
# # 9 9 9
# # 16 16 16 16
# # 25 25 25 25 25
#
# for i in range(1,6):
#        square = i * i
#        for j in range(i):
#            print(square,end=' ')
#        print()

#print cube number pattern
# 1
# 8 8
# 27 27 27
# 64 64 64 64
# 125 125 125 125 125
# for i in range(1,6):
#      cube = i * i * i
#      for j in range(i):
#          print(cube,end=' ')
#      print()

 #       *
 #     * *
 #   * * *
 #  * * * *
 # * * * * *

# rows =5
# for i in range (1,6):  # (rows+1)
#       for j in range(rows-i):
#           print(" ",end=" ")
#       for k in range(i):
#           print(" * ",end=" ")
#       print()

# * * * * *
#  * * * *
#    * * *
#      * *
#        *
#
#
# rows = 5
# for i in range(5,0,-1):
#      for j in range(rows-i):
#          print(' ',end=' ')
#      for k in range(i):
#          print('*',end=' ')
#      print()

#       *
#     * * *
#    * * * * *
#   * * * * * * *
# * * * * * * * * *
# rows = 5
# for i in range(1,rows+1):
#       for j in range(rows-i):
#             print(' ',end=' ')
#          for k in range(1, i*2):
#           print('*',end=' ')

# * * * * * * * * *
#  * * * * * * *
#    * * * * *
#     * * *
#       *
# rows = 5
# for i in range(5,0,-1):
#      for j in range(rows-i):
#          print(' ',end=' ')
#      for k in range(i*2-1):
#          print('*',end=' ')
#      print()

# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")
#     for j in range(1, 2 * i):
#         print(j, end=" ")
#     print()

# n = 5
# for i in range(n, 0, -1):
#     print(" " * (n - i), end="")
#     for j in range(1, 2 * i):
#         print(j, end=" ")
#     print()

# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")
#     for j in range(1, 2 * i):
#         print(i, end=" ")
#     print()

# n = 5
# for i in range(n, 0, -1):
#     print(" " * (n - i), end="")
#     for j in range(1, 2 * i):
#         print(i, end=" ")
#     print()

# n = 5
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()

# n = 5
# for i in range(n, 0, -1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()