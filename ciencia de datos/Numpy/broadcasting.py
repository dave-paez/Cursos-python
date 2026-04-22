import numpy as np

prices = np.array([100,200,300])
discount = np.array([0.9])
discount_prices = prices * discount
print(discount_prices)

prices = np.random.randint(100,500, size=(2,3))
discount = np.array([10,20,30])
discount_prices = prices + discount
print(prices)
print(discount_prices)

array = np.array([1,2,3,4,5])
print(np.all(array > 9))

array_a = np.array([1,2,3])
array_b = np.array([4,5,6])
concatenated = np.concatenate((array_a,array_b))
print(concatenated)

stacked_V = np.vstack((array_a,array_b))
print(stacked_V)

stacked_H = np.hstack((array_a,array_b))
print(stacked_H)

array_c = np.arange(1,10)
split_array = np.split(array,3)
print(array_c)
print(split_array)