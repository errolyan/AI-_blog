# -*- coding:utf-8 -*-
# /usr/bin/python
'''
------------------------------------------------------------------------
   @File Name       :  椭圆曲线
   @Description     :  
   @Envs info       :  Envs name==     python version== 
   @Docker envs     :  pip install xxxx 
   @Change Activity :  2025/10/1  16:57 : build
------------------------------------------------------------------------
   @CodeStyle       :  standard, simple, readable, maintainable, and portable!
   @Author          :  Yan Errol 260187357@qq.com
   @Copyright       :  "Copyright 2025, Yan Errol"
------------------------------------------------------------------------
'''

import warnings

warnings.filterwarnings("ignore")
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2 * np.pi, 100)
a = 2
b = 3
x = a * np.sin(t)
y = b * np.cos(t)

plt.plot(x, y)
plt.title('Ellipse')
plt.axis('equal')
plt.savefig('椭圆曲线.png')