import random
print(random.random()) #prints random decimal num between 0 and 1
print(random.randint(1,6)) 
#validation
x = 7.0
print(x.is_integer()) #True

y = 7.5
print(y.is_integer()) #False

x1 = 7
print(isinstance(x1, int)) #True
x2 = 7.4
print(isinstance(x2, int)) #False