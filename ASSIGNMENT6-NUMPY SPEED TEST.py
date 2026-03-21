'''
Assignment Number (20th Feb 2026)
Assignment Name : NumPy Speed Test
Description : Compare execution time of list vs NumPy.
'''

import numpy as np
import time
size = 1000000
start = time.perf_counter()
list_data = [i*2 for i in range(size)]
end = time.perf_counter()
print("Python list time:", end-start)
start = time.perf_counter()
array_data = np.arange(size)*2
end = time.perf_counter()
print("NumPy array time:", end-start)