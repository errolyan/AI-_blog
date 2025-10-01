# -*- coding:utf-8 -*-
# /usr/bin/python
'''
------------------------------------------------------------------------
   @File Name       :  玫瑰曲线
   @Description     :  玫瑰曲线因其形状酷似玫瑰花而得名，通过调整参数可以得到不同花瓣数量和形状的曲线，极具美感。参数方程为
                        x=cos(kθ)cos(θ)
                        y=cos(kθ)sin(θ)

   @Envs info       :  Envs name==     python version== 
   @Docker envs     :  pip install xxxx 
   @Change Activity :  2025/10/1  16:53 : build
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

# 设置参数
n = 5
d = 2
theta = np.linspace(0, 32 * np.pi, 1000)
k = n / d
x = np.cos(k * theta) * np.cos(theta)
y = np.cos(k * theta) * np.sin(theta)

plt.plot(x, y)
plt.title('Rose Curve')
plt.axis('equal')
plt.savefig('2rose.png')