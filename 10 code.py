import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression 
rng=np.random.RandomState(42) 
a=10*rng.rand(50) 
b=2*a-1+rng.randn(50) 
lr=LinearRegression() 
c=a[:,np.newaxis] 
lr.fit(c,b) 
d=np.linspace(-1,11) 
e=d[:,np.newaxis] 
f=lr.predict(e) 
plt.scatter(a,b) 
plt.plot(d,f) 
plt.title('Simple Linear Regression') 
plt.show()