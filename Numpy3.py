#Matrix operations
import numpy as np 
a=np.array([[1,2],[3,4]])
print(a)

#Dot Product (vector level)
b=np.array([1,2,3,4])
c=np.array([5,6,7,8])
print(np.dot(b,c))

#matrix multiplication
A=np.array([[1,2],[4,5]])
B=np.array([[4,5],[1,2]])
print(A@B)

#Transpose
C=np.array([[1,2,3],[4,5,6]])
D=np.array([[[1,2,3],[3,4,5]],[[5,6,7],[7,8,9]]])
print(C.T)
print(D.T)

#Practice Programs
a1=np.array([[1,3],[2,4]])
a2=np.array([[1,3],[2,4]])
print(np.dot(a1,a2))
a11=np.array([1,3,5,7])
a12=np.array([2,4,6,8])
print(np.dot(a11,a12))
a22=np.array([[1,2,3],[4,5,6]])
print(a22.T)
