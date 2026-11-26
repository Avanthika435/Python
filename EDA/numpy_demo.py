# import numpy as np
# a = np.array([2,3,4])
# print(a)
# print(type(a))
# print(a.ndim)
import numpy

#3 type of array
#1D(x)
#2D(x,y)
#3D(z,x,y)(image,audio,vedio)

# #2D------------------------>
# import numpy as np
# a=np.array([[1,2,3,4,5],[3,4,5,6]])
# print(a)
# print(a.ndim)
# print(a.shape)

#3D------------>
# import numpy as np
# a=np.array([[[1,2,3],[4,5,6],[7,8,9]]])
# print(a)
# print(a.ndim)
# print(a.shape)

#1D shape---------->
# import numpy as np
# a=np.array([1,2,3])
# print(a.shape)
# #2D------------->
# import numpy as np
# a = np.array([[1,2,3],[4,5,6]])
# print(a.shape)
# #3D-------------->
# import numpy as np
# a=np.array([[[1,2,3],[4,5,6],[7,8,9]]])
# print(a.shape)

#zero matrix------------------->
# import numpy as np
# a=np.zeros([3,3],dtype=int)
# print(a)
# print(a.dtype)

#zeros 1D--------->
# import numpy as np
# a=np.zeros([3,],dtype=int)
# print(a)
# print(a.ndim)

#zeros 2D------------->
# import numpy as np
# a=np.zeros([2,3,5],dtype=int)
# print(a)
# print(a.ndim)
# print(a.dtype)

#onces matrix---------------->
#1D-----------
# import numpy as np
# a=np.ones([3,3],dtype=int)
# print(a)
# print(a.size)

#2D-----------
# import numpy as np
# a=np.ones([1,2,3],dtype=int)
# print(a)

#3D-----------
# import numpy as np
# a=np.ones([1,2,3],dtype=int)
# print(a)

#full matrix
# import numpy as np
# a=np.full([3,5,4],fill_value=2)
# print(a)
# print(a.size)

#identity matrix
# import numpy as np
# a=np.identity(3,int)
# print(a)

#addition.
#sub.
#multi.
#div.
# import numpy as np
# a=np.array([1,2,3])
# b=np.array([4,5,6])
# print(f"addition :{a+b}")
# print(f"subtraction:{b-a}")
# print(f"multiplication:{a*b}")
# print(f"division:{a/b}")

#matrix multi
# import numpy as np
# a=np.array([[1,2,3],[4,5,6],[7,8,9],[8,9,3]])
# b=np.array([[4,5,6],[1,2,3],[7,8,9]])
# print(a)
# print(b)
# print('*'*100)
# #print(a*b)
# print(a+b)
# print(a-b)

#dot product(same diamension)
# c=np.dot(a,b)
# print(c)

# import numpy as np
# a=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
# print(a)
# print(sum(a)) #(always in column wise)
#
# import numpy as np
# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# b=np.sum(a,axis=1)
#b=np.sum(a)#----------overall sum
# b=np.sum(a+2)#--------overall sum add2 this is called "brodcasting"
# print(b)
# a=np.array([[1,2,3,4,5,6],[4,5,6,7,6,7],[7,8,9,5,4,3],[10,11,12,13,21,11],[13,14,15,21,11,21]])
# print(a)
# print(a.reshape(2,4))
# d=np.array([[1],[2],[3]])
# print(d)
# print(d.shape)
#
#reshape(rearrange)
# print(a)
# print("x"*100)
# print(a.reshape([6,1]))
#
# print(a.flatten())

#slicing(start,stop,step)----------------->
# import numpy as np
# a=np.array(1,11)
# print(a)
# print(a[2:5])
# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(a)
# print(a[:2])
# print(a[2:4])

import pandas as pd