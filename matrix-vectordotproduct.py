import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float] | int:
    if not a or not a[0]:
        return -1
        
    num_columns = len(a[0])
    vector_length = len(b)
    
    if num_columns != vector_length:
        return -1
        
    
    return [sum(row_val * b_val for row_val, b_val in zip(row, b)) for row in a]