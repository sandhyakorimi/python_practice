# -*- coding: utf-8 -*-
"""
Created on Sun Mar 23 14:13:44 2025

@author: Admin
"""
import statistics
import matplotlib.pyplot as plt
Estimates=[1,23,13,4,2,123,344,321,443,123,432,56,886,987,4598,325,9864,3,67,899,5,543,213,7892,77,33,221,569]
y=[]
Estimates.sort()
tv=int(0.1*(len(Estimates)))
Estimates=Estimates[tv:]
Estimates=Estimates[:len(Estimates)-tv]
for i in range(len(Estimates)):
    y.append(5)
plt.plot(Estimates,y,'r--')
plt.plot([statistics.mean(Estimates)],[5],'ro')
plt.plot([statistics.median(Estimates)],[5],'bs')
plt.plot([375],[5],'g^')