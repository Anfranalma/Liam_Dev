import matplotlib.pyplot as plt

etoiles_coords = [
    (1, 1), (2, 1), (2, 2.5), (2, 4), (2, 5.5),
    (3, 5.5), (4, 5.5), (5, 5.5), (5, 4), (5, 2.5),
    (5, 1), (6, 1), (7, 1), (8, 1), (8, 2.5),
    (8, 4), (8, 5.5), (9, 5.5), (10, 5.5), (11, 5.5),
    (11, 4), (11, 2.5), (11, 1), (12, 1), (13, 1),
    (14, 1), (14, 2.5), (14, 4), (14, 5.5), (15, 5.5),
    (16, 5.5), (17, 5.5), (17, 4), (17, 2.5), (17, 1),
    (18, 1)
    ]
fig, ax = plt.subplots()
fig.set_size_inches(8, 6)
fig.patch.set_facecolor('blue')
fig.patch.set_edgecolor('none')
x_coords, y_coords = zip(*etoiles_coords)
ax.scatter(x_coords, y_coords, color='white', marker='*')
ax.set_xlim(0, 20)
ax.set_ylim(0, 7)
ax.set_aspect('equal')
ax.set_facecolor('blue')
for spine in ax.spines.values():
    spine.set_visible(False)
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
plt.show()