import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

plt.hist(data,bins=15, color='orange', edgecolor='red')
plt.title('Historigram')
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.show()
