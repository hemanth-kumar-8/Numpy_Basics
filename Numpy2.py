#Array operations
import numpy as np 
a=np.array([1,2,3,4])
b=np.array([5,6,7,8])
print(a+b)
print(a*b)
print(a+10)
print(b*2)

#broadcasting
c=np.array([[1,2,3,4],[5,6,7,8]])
d=np.array([5,6,7,8])
print(c+d)

#Mathematical Functions
print(np.sum(a))
print(np.mean(b))
print(np.std(a))
print(np.std(b))
print(np.min(c))
print(np.max(d))
print(np.sum(a,axis=0))
print(np.sum(c,axis=1))

import cv2 as cv
img=cv.imread('download.png')
cv.imshow('Astronaut ',img)
crop=img[50:500,50:500]
cv.imshow('Croped  ',crop)
cv.waitKey(0)
print(np.mean(img))
print(np.max(img))


#Practice Program
arr1=np.array([2,4,6,8])
arr2=np.array([1,3,5,7])
print(arr1+arr2)
print(arr1*arr2)
print(arr1+5)
print(arr2+4)
arr3=np.array([[2,4,6,8],[1,3,5,7]])
print(np.sum(arr3))
print(np.mean(arr3))
print(np.std(arr3))
print(np.sum(arr3,axis=0))
print(np.sum(arr3,axis=1))
