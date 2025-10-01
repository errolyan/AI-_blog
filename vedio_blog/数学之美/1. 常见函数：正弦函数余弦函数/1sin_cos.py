# -*- coding:utf-8 -*-
# /usr/bin/python
'''
------------------------------------------------------------------------
   @File Name       :  1sin_cos.py
   @Description     :  正弦函数与余弦函数
   @Envs info       :  Envs name==     python version== 
   @Docker envs     :  pip install xxxx 
   @Change Activity :  2025/10/1  16:49 : build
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

x = np.linspace(0, 4 * np.pi, 100)
plt.plot(x, np.sin(x), label='sin(x)')
plt.plot(x, np.cos(x), label='cos(x)')
plt.title('Sine and Cosine Functions')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.savefig('1sin_cos.png')

