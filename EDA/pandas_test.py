#series---------->list,tuple,set.dic
#data frame-------->tabular format
import pandas as pd

# import pandas as pd
# s1=pd.Series([2,5,6,7,8])
# print(s1)
#
# s2=pd.Series((2,4,6,7))#----------list
# print(s1)
# print(type(s1))
# print(s1.ndim)
# print(s1.shape)
# print(s1.size)

# import pandas as pd #--------------dic
# s1=pd.Series({'id':101,'fname':'Anu','lname':'p','Age':25,'prof':'Data analyst'})
# print(s1)

#name and prof only want ---(only work at dic)
# s1=pd.Series({'id':101,'fname':'Anu','Age':20,'prof':'Data analyst'},index=['fname','prof'])
# print(s1)

# data=[[101,'Anu','k',25,'kannur','sales',2000],
#        [102,'manu','h',21,'tvk','eng',1000],
#        [103,'Anju','n',23,'ekm','Data analyst',2000],
#        [104,'Raj','n',23,'ekm','Data analyst',3000],
#        [105,'Raju','p',25,'tvk','Data analyst',4000]]
# import pandas as pd
# df=pd.DataFrame(data,columns=['id','fname','lname','age','loc','prof','salary'])
#
# # df.columns=['id','fname','lname','age','loc','prof','salary']
# print(df)
# print('*'*100)
# print(df.shape)
# print('*'*100)
# print(df.head(2))
# print('*'*100)
# print(df.tail(3))
# print('*'*100)
# df['Gender']=['F','M','F','M','M']
# print(df)
# print('*'*100)

#dic
# data={'id':[101,102,103,104,105],
#       'fname':['Anu','manu','anju','raj','raju'],
#       'lname':['k','h','n','n','p'],
#       'age':[23,20,22,23,21],
#       'loc':['kannur','tvk','ekm','ekm','tvk'],
#       'prof':['sales','eng','data analyst','data analyst','data anlyst'],
#       'salary':[2000,1000,2000,3000,4000]}
# import pandas as pd
# df=pd.DataFrame(data)
# print(df)
# print('*'*100)
# print(df.shape)
# print('*'*100)
# df['Gender']=['F','M','F','M','M']
# print(df)
# print('*'*100)

#drop--------------
# print(df.drop(['loc','salary'],axis=1))
# print(df.drop(columns=['loc','salary']))


