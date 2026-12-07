def top_column(matrix):

  max_sum = float('-inf')
  idx = 0

  for col in range(len(matrix[0])):
    curr_sum = 0

    for row in range(len(matrix)):
      curr_sum += matrix[row][col]

    if curr_sum > max_sum:
      max_sum = curr_sum
      idx = col

      

  return idx 

# Time complexity: O(n * m), where n is the number of rows
# and m is the number of columns. We iterate through every
# element in the matrix exactly once.

# Space complexity: O(1), since we only use a fixed number
# of variables and don't create additional data structures
# that grow with the input size.


# Test cases
matrix_1 = ((5, 6, 7, 8),
            (3, 9, 2, 5),
            (2, 1, 9, 2))
assert top_column(matrix_1) == 2

matrix_2 = ((1, 2),
            (3, 4))
assert top_column(matrix_2) == 1

matrix_3 = ((3,),
            (4,),
            (9,))
assert top_column(matrix_3) == 0

matrix_4 = ((-2, -1, -3),)
assert top_column(matrix_4) == 1

print("All tests passed!")
print("Finished early? Discuss time & space complexity")