# -*- coding: utf-8 -*-
"""
Created on Tue Apr 18 22:11:44 2023

@author: Adrien Rivollet

    Le but de ce programme est de créer un dictionnaire de tous les mots en leur
    associant un score lié aux occurences des lettres du mot
    
    CECI EST LANCIENNE METHODE DE SCORAGE, QUI PREND DES PLOMBES
    n*n!
    BOSSER SUR LA NOUVELLE (n! ?)
"""

import numpy as np
#from itertools import chain

#Lire le fichier et tout mettre dans un bigtab
with open('mots.txt') as f:
    mots = []
    for line in f: # read rest of lines
        mots.append(line.split('\n')[0])
        

mots=['bcade','fgahi'] #liste reduite pour debug
#Calcul initial des scores
"""
Regles choisies:
    - pour chaque occurence d'une lettre, +1
    - si la lettre est au meme endroit, re +1
    - si la meme lettre apparait plusieurs fois dans le mot, reduction du score
    par une regle etablie (division du score, puissance, a voir)

Ces regles peuvent (et devraient !) etre modifiees apres des tests sur le jeu
"""
print('On va faire les scores')
nmots=len(mots)
nlettres=len(mots[0])
dicomots= []
for i in range(nmots): #on regarde pour chaque mot
    score=-2*nlettres
    mot=mots[i]
    lettres=[*mot]
    print('On teste ',mot)
    for j in range(nlettres): #pour ce mot, chaque lettre
        lettre=lettres[j]
        print('On teste ',lettre)
        for k in range(nmots): #est comparée à chaque mot
            mottest=mots[k]
            completion=100*i/nmots
            print('Contre ',mottest,'   Completion: mot ',i,', ',completion,'%')
            if lettre in mottest: #si la lettre checkée est dans le mot
                for l in range(nlettres): #on note combien de fois elle y est
                    print(lettre,' vs ',mottest[l])
                    if lettre==mottest[l]: #a chaque fois qu'elle y est, score++
                        score+=1
                        print('oke')
                        if l==j: #bonus +1 si elle est au meme endroit dans les deux mots !
                            score+=1
                            print('ooke')
    dicomots.append([mot,score]) #on ajoute le mot actuel à l'entrée
dicomots=np.array(dicomots)

#Prise en compte lettre repetee


write=False #reecrire 'dicomots.txt' ?
if write:
    print('J ecris...')
    with open('dicomots.txt', 'w') as f:
        for i in range(len(mots)):
            mot=mots[i]
            f.write(mot+' '+str(dicomots[mot])+'\n')
    