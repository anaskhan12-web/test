# NUMPY BASICS
import numpy as np
# create an array with 10 0's and 1's
# arr=[0 for i in range(10)]
# arr1=np.array(arr)
# print(arr1)
# create a 1D to 2D
# arr=[1,2,3,4]
# arr1=np.array(arr)
# print(arr1.reshape(2,2))
# create identity matrix
# a=[[1,0,0],[0,1,0],[0,0,1]]
# b=np.array(a)
# print(b)
# arr=[2]*20
# b=np.array(arr)
# c=b.reshape(5,4)
# print(c)
# indexixng and slicing on 2D
# a=[[1,2,4],[5,6,7],[8,9,10]]
# print(a[1][1])
# create 2 one-D array and perform airthemetic operation
# a=[1,2,3,4]
# b=[5,6,7,8]
# c=np.array(a)
# d=np.array(b)
# print(np.add(c,d))
# print(np.subtract(c,d))
# print(np.power(c,d))
# print(np.matmul(c,d))
# print(np.divide(c,d))
# print(np.floor_divide(c,d))
# Statistical operation
# a=np.array([10,20,30,40,50,60])
# print(np.max(a))
# print(np.min(a))
# print(np.mean(a))
# print(np.median(a))
# print(np.var(a))
# print(np.std(a))
# create a2d into 3d
# a=[[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]]
# b=np.array(a)
# print(b.reshape(2,1,3))
# print(b.ndim)
# Using function of numpy to create a identity matrix
# a=np.identity(3,int)
# print(np.ndim(a))
a=np.array([1,2,4,5,6])
b=np.array([6,7,8,9,10])
print(np.add(a,b))
print(np.max(a))
print(np.var(a))
print(np.std(a))