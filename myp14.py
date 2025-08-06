# -*- coding: utf-8 -*-
"""
Created on Fri Apr  4 20:56:14 2025

@author: Admin
"""

movies=['anand','drishyam','nayakan','anbe shivam','gol mal','vikram veda','blac friday','dangal','manichitrathalu','tahre zameen par']

def play():
    p1name = input("player1: Please enter our name:")
    p2name = input("player2: Please enter our name:")
    pp1=0
    pp2=0
    turn=0
    willing=True
    while(willing):
        if turn%2==0:
            #player1
            print(p1name,"your turn")
            picked_movie = random.choice(movies)
            qn=create_question(picked_movie)
            print qn
            
            not_said=True
            while not_said:
                letter=input('your letter:')
                if(is_present(letter,picked_movie)):
                    #unlock
                else:
                    print(lettter,'not found')
        else:
            #player2
        turn=turn+1
play()