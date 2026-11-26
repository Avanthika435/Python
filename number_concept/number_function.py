# def is_prime(num):
#     if num <= 1:
#         return False
#
#     for i in range(2, num):
#         if num % i == 0:
#             return False
#
#     return True
#
#
# def is_armstrong(num):
#     temp = num
#     total = 0
#     digit = len(str(num))
#
#     while temp > 0:
#         rem = temp % 10
#         total = total + rem ** digit
#         temp //= 10
#
#     return total == num
#
#
# def is_perfect(num):
#     total = 0
#
#     for i in range(1, num):
#         if num % i == 0:
#             total += i
#
#     return total == num
#
#
# def is_happy(num):
#     while num != 1 and num != 4:
#         total = 0
#         while num > 0:
#             rem = num % 10
#             total = total + rem ** 2
#             num //= 10
#         num = total
#
#     return num == 1
#
#
# def is_harshad(num):
#     temp = num
#     total = 0

    # while temp > 0:
    #     rem = temp % 10
    #     total += rem
    #     temp //= 10
    #
    # return num % total == 0