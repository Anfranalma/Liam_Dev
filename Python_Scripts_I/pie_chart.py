import matplotlib.pyplot as plt

labels = ['Category A','Category B','Category C','Category D','Category E','Category F','Category G','Category H']
sizes = [5,10,10,25,12,13,7,23]

plt.pie(sizes, labels=labels, autopct = '%1.1f%%')
plt.title('Pie Chart')
plt.show()