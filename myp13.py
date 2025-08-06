# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 21:32:01 2025

@author: Admin
"""

import random
year = random.randint(1993, 2018)
print(year)
if (year % 4==0 and year % 100!=0 or year%400 ==0):
    print("Given year is leap year")
else:
    print("Given year is not a leap year")
    
    
    
    
    Python 3.12.7 | packaged by Anaconda, Inc. | (main, Oct  4 2024, 13:17:27) [MSC v.1929 64 bit (AMD64)]
    Type "copyright", "credits" or "license" for more information.

    IPython 8.27.0 -- An enhanced Interactive Python.

    datetime.date.today().strftime("%Y")
    Traceback (most recent call last):

      Cell In[1], line 1
        datetime.date.today().strftime("%Y")

    NameError: name 'datetime' is not defined










    datetime.date.today().strftime("%Y")
    Traceback (most recent call last):

      Cell In[2], line 1
        datetime.date.today().strftime("%Y")

    NameError: name 'datetime' is not defined


    datetime.date.today()
    Traceback (most recent call last):

      Cell In[3], line 1
        datetime.date.today()

    NameError: name 'datetime' is not defined


    datetime.date.today()
    Traceback (most recent call last):

      Cell In[4], line 1
        datetime.date.today()

    NameError: name 'datetime' is not defined


    import datetime

    datetime.date.today()
    Out[6]: datetime.date(2025, 4, 4)

    datetime.date.today().strftime(%Y")
      Cell In[7], line 1
        datetime.date.today().strftime(%Y")
                                         ^
    SyntaxError: unterminated string literal (detected at line 1)


    datetime.date.today().strftime("%Y")
    Out[8]: '2025'

    datetime.date.today().strftime("%B")
    Out[9]: 'April'

    datetime.date.today().strftime("%d")
    Out[10]: '04'

    print("week number of the mmonth", datetime.date.today().strftime("%w"))
    week number of the mmonth 5

    print("week day of the week",satetime.sate.today().strtime("%W"))
    Traceback (most recent call last):

      Cell In[12], line 1
        print("week day of the week",satetime.sate.today().strtime("%W"))

    NameError: name 'satetime' is not defined


    print("week day of the month",datetime.date.today().strtime("%W"))
    Traceback (most recent call last):

      Cell In[13], line 1
        print("week day of the month",datetime.date.today().strtime("%W"))

    AttributeError: 'datetime.date' object has no attribute 'strtime'


    print("week day of the month",datetime.date.today().strftime("%W"))
    week day of the month 13

    print("week day of the week",satetime.sate.today().strtime("%w"))
    Traceback (most recent call last):

      Cell In[15], line 1
        print("week day of the week",satetime.sate.today().strtime("%w"))

    NameError: name 'satetime' is not defined


    print("week day of the week",datetime.date.today().strtime("%w"))
    Traceback (most recent call last):

      Cell In[16], line 1
        print("week day of the week",datetime.date.today().strtime("%w"))

    AttributeError: 'datetime.date' object has no attribute 'strtime'


    print("week day of the week",datetime.date.today().strftime("%w"))
    week day of the week 5

    print("day of year", datetime.date.today().strftime("%j"))
    day of year 094

    print("day of the week", datetime.date.today().strftime("%A"))



    day of the week Friday

    datetime.datetime.now()
    Out[20]: datetime.datetime(2025, 4, 4, 20, 55, 40, 58042)
