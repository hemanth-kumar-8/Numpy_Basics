#Random Module
import numpy as np
a=np.random.rand(3)
print(a)

#Intergers

b=np.random.randint(0,10,(2,3))
print(b)

#normalization

c=np.random.randn(3,3)
print(c)

#Set Seed

d=np.random.seed(42)
print(d)

#Data Augmentation
import cv2 as cv
img=cv.imread('space1.jpg')
img=img[100:400,100:400]
cv.imshow('Croped ',img)
noise=np.random.randint(0,10,(img.shape),'uint8')
new_img=img+noise
cv.imshow("Noised ",new_img)
cv.waitKey(0)


#Vectorization

#without Vectorization

arr=np.array([1,2,3,4])
res=[]
for i in arr:
    res.append(i*2)
print(res)

#with Vectorization

arr1=np.array([1,2,3,4])
arr2=arr1*2
print(arr2)

#Practice programs

r1=np.random.rand(5)
print(r1)
r2=np.random.rand(3,3)
print(r2)

r3=np.array([[1,2,3,1],[4,5,6,8],[7,8,9,3],[2,4,6,8]])
#noise=np.random.randint(0,8,(r3.shape))
#print(r3)
#print(noise)

result=[]
for i in r3:
    result.append(i*3)
print(result)

r4=r3*3
print(r4)

r5=r4[r4>20]
print(r5)