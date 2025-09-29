import numpy as np
import matplotlib.pyplot as plt

for i in range(3,1000):
	plt.scatter(i, np.sin(((3.14/2)*(np.sqrt(i))+1)*(np.arcsin(1/np.sqrt(i))))**2)
	print(np.sin(((3.14/2)*(np.sqrt(i))+1)*(np.arcsin(1/np.sqrt(i))))**2)

plt.show()
	
