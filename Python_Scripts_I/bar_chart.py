import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D', 'E', 'F']
values= [25,40,36,30,20,42]

plt.bar(categories, values)
plt.title('Bar Chart')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.show()