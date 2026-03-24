import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.datasets import load_digits 
from sklearn.model_selection import learning_curve 
dataset=load_digits() 
x,y=dataset.data,dataset.target 
sizes,training_scores,testing_scores=learning_curve(KNeighborsClassifier(),x,y,cv= 
10,train_sizes=np.linspace(0.01,1,50)) 
mean_training=np.mean(training_scores,axis=1) 
mean_testing=np.mean(testing_scores,axis=1) 
plt.plot(sizes,mean_training,'--b',label='Training score') 
plt.plot(sizes,mean_testing,'g',label='Cross-validation score') 
plt.title('Learning Curve for KNN Classifier') 
plt.xlabel('Training set size') 
plt.ylabel('Accuracy score') 
plt.legend() 
plt.show()