#Reshaping & Transformations
import numpy as np

#reshape--> Used to change the Structure

a=np.array([1,2,3,4,5,6,7,8])
#b=a.reshape(4,2)
d=a.reshape(4,-1)
#print(b)
print(d)

#Flatten--> Used to convert any array into 1D array

e=np.array([[1,2,3],[4,5,6]])
f=e.flatten()
f[0]=100
print(e)
print(f)

#ravel-->Used for same but can be changeble

g=np.array([[1,2,3],[4,5,6]])
h=g.ravel()
h[0]=100
print(g)
print(h)

#Practice Program
import cv2 as cv
img=cv.imread('133832143553011019.jpg')
cv.imshow('City ',img)
crop=img[100:400,100:400]
cv.imshow('Croped ',crop)


flat=img.flatten()
cv.imshow('Flattened ',flat)

img2=flat.reshape(img.shape)
cv.imshow("original ",img2)

cv.waitKey(0)

#Practice Programs 

arr1=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
re1=arr1.reshape(3,4)
re2=arr1.reshape(2,6)
print(re1)
print(re2)

arr2=np.array([[1,3,5,7],[2,4,6,8]])
flat=arr2.flatten()
flat[1]=120
print(arr2)
#print(flat)
rav=arr2.ravel()
rav[1]=120
#print(rav)
print(arr2)