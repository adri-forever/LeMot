# -*- coding: utf-8 -*-
"""
Created on Tue Apr 18 15:53:53 2023

@author: Adrien Rivollet

Le but de ce script est de nettoyer le lexique et de créer le dictionnaire scoré
    - retirer les mots n'ayant pas le bon nombre de lettres
    - retirer les mots contenant des caractères interdits (espaces,tirets)
    - remplacer les caractères accentués (é -> e)
    - éliminer les doublons causés par l'écrasement des accents
"""
import numpy as np

#Lire le fichier et tout mettre dans un bigtab
with open('Lexique383\customizations\colonnesfiltres_0.csv') as f:
    array = []
    for line in f: # read rest of lines
        array.append(line.split(';'))
        
bigtab=np.array(array)

#On garde que les 5 lettres
nombreLettres = []
col_nb_let=1
print('Nombre de lettres')
for i in range(1,len(bigtab)):
    if int(bigtab[i][col_nb_let])==5:
        nombreLettres.append(bigtab[i][0])
        
nombreLettres=np.array(nombreLettres)

#On transforme les accents
pasAccents = nombreLettres[:]
print('Nik les accents')
for i in range(len(pasAccents)):
    nett=pasAccents[i]
    nett=nett.replace('é','e')
    nett=nett.replace('è','e')
    nett=nett.replace('ç','c')
    nett=nett.replace('à','a')
    nett=nett.replace('ù','u')
    nett=nett.replace('â','a')
    nett=nett.replace('ê','e')
    nett=nett.replace('û','u')
    nett=nett.replace('î','i')
    nett=nett.replace('ï','i')
    nett=nett.replace('ô','o')
    pasAccents[i]=nett

pasAccents=np.array(pasAccents)

#On supprime les tirets
pasTirets = [pasAccents[0]]
print('J aime pas les tirets :(')
for i in range(1,len(pasAccents)):
    if '-' not in pasAccents[i]:
        pasTirets.append(pasAccents[i])

pasTirets=np.array(pasTirets)

#On supprime les mots doubles
mots = [pasTirets[0]]
print('Pas de mots en doubles!')
for i in range(1,len(pasTirets)):
    doublon=0 ; j=0
    while(j<len(mots)):
        if pasTirets[i]==mots[j]:
            doublon=1
            j=len(mots)
        j+=1
    if doublon==0:
        #print(pasTirets[i],', j ajoute') #debug
        mots.append(pasTirets[i])

mots=np.array(mots)
write=True #reecrire 'mots.txt' ?
if write:
    print('J ecris...')
    with open('mots.txt', 'w') as f:
        for i in range(len(mots)):
            f.write(mots[i]+'\n')