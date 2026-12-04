#pip install numpy # To install numpy library

# import numpy as np

# val = np.array([1,2,3,4,5])
# for x in val:
#     print(x, end = " ")


#---------------------------------------------------------------------------------

# NumPy operations

# 1. linspace: Divides the range into equal parts
# import numpy as np
# val = np.linspace(10,20,5)
# print(val) #OP [10. 12.5 15. 17.5 20]


# 2. arange(): Adds specified number to the initial element until the last element
# import numpy as np
# val = np.arange(10,20,2)
# print(val) #OP [10,12,14,16,18]

# 3. zeros(), ones() and full()
import numpy as np
val = np.zeros(3)
print(val) #OP [0. 0. 0.]

val1 = np.ones([2,2])
print(val1)
# OP [[1,1][1,1]]

val2 = np.full([2,2],2)
print(val2)
# OP [[2,2][2,2]]
