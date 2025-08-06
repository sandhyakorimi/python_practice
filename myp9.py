# -*- coding: utf-8 -*-
"""
Created on Wed Mar 26 06:47:38 2025

@author: Admin
"""

with open("file1.txt","r+") as myfile:
    print(myfile.read())
    myfile.write("I am fine")
myfile.close()