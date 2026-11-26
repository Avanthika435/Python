# *
# **
# ***
# ****
# *****
# for i in range(1,5):
#     for j in range(1,i+1):
#         print('*',end="")
#     print()

# 1
# 22
# 333
# 4444
# 55555
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(i,end="")
#     print()

# *****
# ****
# ***
# **
# *
# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print('*',end='')
#     print()

# 12345
# 1234
# 123
# 12
# 1
# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end='')
#     print()

# 1
# 22
# 333
# 4444
# 55555
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(i,end='')
#     print()

# 12345
# 12345
# 12345
# 12345
# for i in range(1,6):
#     for j in range(1,6):
#         print(j,end='')
#     print()

#
# for i in range(1,6):
#     for j in range(1,i+1):
#         print('*',end='')
#     print()

# 54321
# 54321
# 54321
# 54321
# for i in range(5,0,-1):
#     for j in range(5,0,-1):
#         print(j,end='')
#     print()

#     *
#    * *
#   * * *
#  * * * *
# * * * * *

# n=5
# for i in range(1,n+1):
#      print(' '* (n-i)+'* '*(i*2-1))

#     *
#    * *
#   * * *
#  * * * *
# * * * * *
#  * * * *
#   * * * 
#    * *
#     *
# n=5
# for i in range(1,n+1):
#     print(' '*(n-i)+'* '*i)
# for i in range(n-1,0,-1):
#     print(' '*(n-i)+'* '*i)

#     1
#    1 2
#   1 2 3
#  1 2 3 4
# 1 2 3 4 5
# n=5
# for i in range(1,n+1):
#      print(' '*(n-i),end=' ')
#      for j in range(1,i+1):
#          print(j,end=' ')
#      print()

#     A
#    A B
#   A B C
#  A B C D
# A B C D E
# n=5
# for i in range(1,n+1):
#     print(' '*(n-i),end=' ')
#     for j in range(i):
#         print(chr(65+j),end=' ')
#     print()

# * * * * *
#  * * * *
#   * * *
#    * *
#     *
# n=5
# for i in range(n,0,-1):
#     print(' '*(n-i)+'* '*i)

#     1
#    2 3
#   4 5 6
# 7 8 9 10
# n=4
# num=1
# for i in range(1,n+1):
#     print(' '*(n-i),end='')
#     for j in range(i):
#        print(num,end=' ')
#        num+=1
#     print()

#even number
# 2
# 2 4
# 2 4 6
# 2 4 6 8
# n=4
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j*2,end=' ')
#     print()


# n=4
# for i in range(1,n+1):
#     print(' '*(n-i),end=' ')
#     for j in range(1,i+1):
#         if i%j==0:
#          print(j,end=' ')
#     print()

# n=4
# num=2
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num,end=' ')
#         num+=2
#     print()

# 15 14 13 12
# 12 11 10
# 10 9
# 9 8
# 8
# n=5
# num=15
# for i in range(4,0,-1):
#     temp=num
#     for j in range(i):
#         print(temp,end=' ')
#         temp-=1
#     print()
#     num-=(i-1)

# 20 19 18 17
# 17 16 15
# 15 14
# 14
# n=4
# num=20
# for i in range(4,0,-1):
#     temp=num
#     for j in range(i):
#         print(temp,end=' ')
#         temp-=1
#     print()
#     num-=(i-1)

# n=4
# for i in range(4):
#     print('*',end=' ')

# n=5
# for i in range(5,0,-1):
#      for j in range(1,i+1):
#          print('*',end="")
#      print()

n=5
for i in range(n-1,0,-1):
    for j in range(i):
        print(" ",end=" ")
    for j in range(n-i):
        print("*",end=" ")
    print()

