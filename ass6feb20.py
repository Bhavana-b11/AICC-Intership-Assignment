

import time
import numpy as np

# Test with Python list
python_list = list(range(1_000_000))

start_time = time.time()
python_result = [x * 2 for x in python_list]   # simple operation
end_time = time.time()
python_time = end_time - start_time

# Test with NumPy array
numpy_array = np.arange(1_000_000)

start_time = time.time()
numpy_result = numpy_array * 2   # vectorized operation
end_time = time.time()
numpy_time = end_time - start_time

# Print results
print("--- Execution Time ---")
print(f"Python List: {python_time:.6f} seconds")
print(f"NumPy Array: {numpy_time:.6f} seconds")

# Observations
print("\n--- Observations ---")
print("1. NumPy arrays are significantly faster than Python lists for large-scale numerical operations.")
print("2. NumPy uses optimized C-based implementations and vectorization, reducing loop overhead.")
print("3. Python lists are flexible but slower because they store objects, while NumPy arrays store raw data in contiguous memory.")
