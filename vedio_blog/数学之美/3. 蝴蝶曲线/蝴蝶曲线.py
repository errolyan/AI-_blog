# -*- coding:utf-8 -*-
# /usr/bin/python
'''
------------------------------------------------------------------------
   @File Name       :  蝴蝶曲线
   @Description     :  
   @Envs info       :  Envs name==     python version== 
   @Docker envs     :  pip install xxxx 
   @Change Activity :  2025/10/1  16:56 : build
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

t = np.linspace(0, 12 * np.pi, 1000)
x = np.sin(t) * (np.exp(np.cos(t)) - 2 * np.cos(4 * t) - np.sin(t / 12) ** 5)
y = np.cos(t) * (np.exp(np.cos(t)) - 2 * np.cos(4 * t) - np.sin(t / 12) ** 5)

plt.plot(x, y)
plt.title('Butterfly Curve')
plt.axis('equal')
plt.savefig('2butterfly.png')
