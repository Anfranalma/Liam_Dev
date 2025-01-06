import numpy as np

def swap_rows(M, row_index_1, row_index_2):
    M = M.copy()
    M[[row_index_1, row_index_2]] = M[[row_index_2,row_index_1]]
    return M

def get_index_first_non_zero_value_from_column(M, column, starting_row):
    column_array = M[starting_row:,column]
    for i, val in enumerate(column_array):
        if not np.isclose(val,0,atol= 1e-5):
            index = i + starting_row
            return index
    return -1

def get_index_first_non_zero_value_from_row(M,row,augmented = False):
    M = M.copy()
    if augmented == True:
        M = M[:,:-1]

    row_array = M[row]
    for i, val in enumerate(row_array):
        if not np.isclose(val,0,atol = 1e-5):
            return i
    return -1

def augmented_matrix(A,B):
    aumented_M = np.hstack((A,B))
    return aumented_M

M= np.array([
    [1,3,6],
    [0,-5,2],
    [-4,5,8]
])

N=np.array([
    [0,5,-3,6,8],
    [0,6,3,8,1],
    [0,0,0,0,0],
    [0,0,0,0,7],
    [0,2,1,0,4]
])

M_swapped = swap_rows(M,0,2)

A = np.array([[1,2,3], [3,4,5],[4,5,6]])
B = np.array([[1],[5],[7]])


print(M)
print()
print(M_swapped)
print()
print(N)
print()

print(get_index_first_non_zero_value_from_column(N,column=0,starting_row=0))
print()
print(get_index_first_non_zero_value_from_column(N,column=-1,starting_row=2))
print()
print(f'Output for row 2: {get_index_first_non_zero_value_from_row(N,2)}')
print(f'Output for row 3: {get_index_first_non_zero_value_from_row(N,3)}')
print(f'Output for row 3 augmented: {get_index_first_non_zero_value_from_row(N,3,augmented=True)}')
print()
print(augmented_matrix(A,B))