# -*- coding: utf-8 -*-
"""
Created on Tue Apr 18 22:11:44 2023

@author: Adrien Rivollet

    Le but de ce programme est de créer un dictionnaire de tous les mots en leur
    associant un score lié aux occurences des lettres du mot
    
    Regles choisies:
        - pour chaque occurence d'une lettre, +1
        - si la lettre est au meme endroit, re +1
        - ponderation du score en fonction du nombre de lettres repetees dans le
        mot par une regle etablie (division du score, puissance, a voir)
        (pour le moment c'est la division qui est choisie)

    exemple: l'inter-contribution de 2 mots n'ayant aucune lettre en commun est nulle
        (+0 pour chaque score)
    remarque: le score est calcule par rapport a tous les AUTRES mots, donc pas d'auto-
        -contribution (l'histoire des 2*5=10 points gratuits, car 5 lettres placees
        au bon endroit)

    Ces regles peuvent (et devraient !) etre modifiees apres des tests sur le jeu
"""

import numpy as np

#Lire le fichier et tout mettre dans un bigtab
with open('mots.txt') as f:
    mots = []
    for line in f: # read rest of lines
        mots.append(line.split('\n')[0])

#mots=['bbcce','ccccc','abcde'] #liste reduite pour debug

#Calcul des scores, selon les regles expliquees en entête
print('On va faire les scores')
nmots=len(mots)
nlettres=len(mots[0])
dicomots= []
scores=np.zeros((nmots,1))

for i in range(nmots): #on regarde pour chaque mot
    mot=mots[i]
    lettres=[*mot] #chaque lettre separee dans un array au lieu d'un string
    tri=[] #ne contiendra que des lettres differentes, pour la ponderation
    print('On teste ',mot)
    for j in range(nlettres): #pour ce mot, chaque lettre
        lettre=lettres[j]
        print('On teste ',lettre)
        if lettres[j] not in tri: #test de repetitions de lettres
            tri.append(lettres[j]) #ajout d'une nouvelle lettre
        for k in range(i+1,nmots): #est comparée à chaque mot
            mottest=mots[k]
            completion=round(100*i/nmots,2)
            print('Contre ',mottest,'   Completion: mot ',i,', ',completion,'%')
            if lettre in mottest: #si la lettre checkée est dans le mot
                for l in range(nlettres): #on note combien de fois elle y est
                    print(lettre,' vs ',mottest[l])
                    if lettre==mottest[l]: #a chaque fois qu'elle y est, score++
                        scores[i]+=1
                        scores[k]+=1
                        print('oke')
                        if l==j: #bonus +1 si elle est au meme endroit dans les deux mots !
                            scores[i]+=1
                            scores[k]+=1
                            print('ooke')
    bal=nlettres+1-len(tri) #balanceur / ponderateur
    print('Pour ',mot,', bal = ',bal)
    scores[i]=round(scores[i]/bal,0) #ponderateur par division
    dicomots.append([mot,scores[i][0]]) #ajout de la nouvelle entree
dicomots=np.array(dicomots)
    
#Ecriture dans un fichier externe
write=True #reecrire 'dicomots.txt' ?
if write:
    print('J ecris...')
    with open('dicomots.txt', 'w') as f:
        for i in range(len(mots)):
            f.write(dicomots[i][0]+' '+dicomots[i][1]+'\n')
    