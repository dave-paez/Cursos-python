import numpy as np

a = np.array([[1,2,],[3,4]])
b = np.array([[5,6],[7,8]])

#Suma
sum = a + b
print(sum)

#Multiplicacion
product = np.dot(a,b)
print(product)

a = np.array([[1,2,],[3,4]])
det_a = np.linalg.det(a)
inv_a = np.linalg.inv(a)
print(a)
print(det_a)
print(inv_a)

#Resolver ax = b
b = np.array([9,11])
x = np.linalg.solve(a,b)
print(x)
