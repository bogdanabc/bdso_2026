# coding: utf-8
print('PyDev console: using IPython 9.19.1\n')

import sys; print('Python %s on %s' % (sys.version, sys.platform))
sys.path.extend(['G:\\4.130.2.25 ОФвЦОС\\БДСО\\Hugol'])
import numpy as np
x= np.arange(1,10)
np.__version__
np.array([1,2,3,4,5,6])
py_list = [3.14,4,2,3,4]
x1 = np.array(py_list)
np.array([1,2,3,4,5], dtype='float32')
np.array([range(i, i + 3) for i in [2,4,6]])
x2 = np.array([range(i, i + 3) for i in [2,4,6]])
np.zeros(10, dtype=int)
np.ones((3,5), dtype=float)
np.ones((3,5), dtype=float32)
np.full((3,5), 3.14)
np.arange(0,20,2)
np.linspace(0,1,5)
np,random.random((3,3))
np.random.random((3,3))
rng = np.random.default_rng(seed=42)
rng2 = np.random.default_rng(seed=42)
print(rng, rng2)
print(rng -rng2)
x3 = rng.random((3,3))
print(x3)
np.random.normal(0,1,(3,3))
np.random.normal(1,0.3,(3,3))
np.random.randin(0,10,(3,3))
np.random.randint(0,10,(3,3))
np.eye(3)
x4 = np.eye(3)
np.empty(3)
np.empty(3)
np.empty(3)
np.empty(3)
np.empty(3)
np.empty(3)
from fdb.ibase import int8_t

np.arange(1,10, dtype=int8_t)
from fdb.ibase import int8_t

x5 = np.arange(1,10, dtype=int8_t)
x5[0] =128
x5[0] =127
from pickletools import uint8

from fdb.ibase import int8_t

x5 = np.arange(1,10, dtype=uint8)
from pickletools import uint8

from fdb.ibase import int8_t, uint8_t

x5 = np.arange(1,10, dtype=uint8_t)
from pickletools import uint8

x5 = np.arange(1,10, dtype=uint8_t)
x5[0]= 128
x5[0]= 256
x5[0]= 255
x5 =  np.arange(1, 10)
x5 =  np.arange(1, 10, dtype=complex)
x5[0] = (1+2j) 
x5[1] = (5+1j) 
y = x5[0]+ x5[1]
y = x5[0] * x5[1]
print(y)
print(In)
get_ipython().run_line_magic('notebook', 'practice_12_12_2026.ipynb')
get_ipython().run_line_magic('history', '-n -f practice_12_12_2026.ipynb')
