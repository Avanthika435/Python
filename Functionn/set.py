

# st={2,1,3,4,4,5,10}
#print(len(st))
#print(max(st))
#print(sum(st))

# st.add(20)     #use add another number and single value store
# print(st)

# st.update([8,9])    #multiple value store
# print(st)

#remove method
# st.remove(10)
# print(st)
# #dicard method
# st.dicard(15)
# print(st)

#set operation
#
#union
# st3=set1.union(set2)
# print(st3)
# set3=set1.intersection(set2)
# print(set3)
# set3=set2.difference(set1)
# print(set3)

# sen='cat hat rat hat hat rat cat rat'
# lst=[]
#cat=2
#hat=3
#rat=3
# word=sen.split()
# print(word)
# for i in word:
#     if i not in lst:
#         lst.append(i)
#     print(f'{i}:{word.count(i)}')

import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Password@123"
)
if conn.is_connected():
    print("Connected to mysql")
#------------------------------------------
mydb=conn.cursor()
mydb.execute("select * from student.student")
rows=mydb.fetchall()
for i in rows:
    print(i)