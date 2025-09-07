# -*- coding: utf-8 -*-
"""
Created on Thu Apr 20 09:49:51 2023

@author: Adrien Rivollet

Ce programme a pour but de resoudre le jeu Le Mot en français.
Le solveur est fixe: les scores des mots ne sont pas updates au fil du jeu.

Regles du jeu:
    - 6 essais pour trouver un mot de 5 lettres de la langue française, sans indication
    de départ (pas de première lettre)
    - Seul les mots qui existent ne peuvent être entrés (abcde n'est pas valide)
    - A chaque entree de mot le jeu va nous donner des indications sur les lettres:
        - gris/noir: la lettre n'est pas présente dans le mot
        - jaune: la lettre est présente une ou plusieurs fois dans le mot, mais
        pas à cet endroit
        - vert: le mot contient cette lettre à cet endroit

"""

import numpy as np

def cherchemax(array): #parmi la liste de nombre, rend la plus grande val (+index)
    toploc=0
    topval=0
    for i in range(len(array)):
        if topval<array[i]:
            toploc=i
            topval=array[i]
    return [toploc,topval]

def topn(array,n): #parmi la liste de nombre donnee, rend les n plus grandes vals (+index)
    n=min(n,len(array)) #Si y'a plus assez de mots, pas afficher n'importe quoi    
    toploc=np.zeros(n)
    topval=np.zeros(n)    
    if n!=1:
        for i in range(len(array)):
            j=0
            while j<n:
                #print(topval[j],' < ',array[i])
                if topval[j]<array[i]:
                    for k in range(n-1,j,-1):
                        #print(n-1,' ',j-1,' ',k)
                        toploc[k]=toploc[k-1]
                        toploc[k-1]=i
                        topval[k]=topval[k-1]
                        topval[k-1]=array[i]
                    j=n+1
                j+=1
        locs=[int(x) for x in toploc]
        vals=[int(x) for x in topval]
    else:
        [toploc,topval]=cherchemax(array)
        locs=[toploc]
        vals=[topval]
    return [locs,vals]

def aff_topn(mots,locs,vals): #Affiche les mots correspondants aux locs, avec leur score
    for i in range(len(locs)):
        print(mots[locs[i]],'(score :',vals[i],')')

def depaqueteur(dico): #A partir d'un dictionnaire, rend la liste des cles et valeurs
    mots=list(dicomots.keys())
    scores=[int(x) for x in list(dicomots.values())]
    return [mots,scores]

#def paqueteur(mots,scores)
    
def scribeM(mots):
    while True:
        mot=input('Quel mot as-tu entre? ').lower()
        mot=mot.replace('é','e') #Nettoyage des accents
        mot=mot.replace('è','e')
        mot=mot.replace('ç','c')
        mot=mot.replace('à','a')
        mot=mot.replace('ù','u')
        mot=mot.replace('â','a')
        mot=mot.replace('ê','e')
        mot=mot.replace('û','u')
        mot=mot.replace('î','i')
        mot=mot.replace('ï','i')
        mot=mot.replace('ô','o')
        if mot not in mots:
            print(' -- Pas un mot valide !\n')
        else:
            break
    return mot
    
def scribeR():
    chars='vjg' #Liste des chars autorises
    while True:
        resu=input('Resultat du mot?\n Vert: v ; Jaune: j ; Gris: g\n')
        condi=0
        if len(resu)!=5: #Longueur du mot
            condi+=1
        for char in resu: #On verifie que seuls les chars autorises soient dans le mot
            if char not in chars:
                condi+=1
                print(' -- Tu ne dois entrer que des v, j, ou g !\n')
        if condi==0:
            break
    return resu
    

naff=5 #Combien de mots du top score afficher
babymode=True #Une seule possibilite de mot
babymode=False

if babymode:
    naff=1

#Importation du lexique score
with open('dicomots.txt') as f:
    lexique = []
    for line in f: # read rest of lines
        lexique.append([str(x) for x in line.split()])
lexique=np.array(lexique)

dicomots = {} #Creation du dictonnaire
for i in range(len(lexique)):
    dicomots[lexique[i][0]]=int(float(lexique[i][1]))
#print(dicomots)

[mots,scores]=depaqueteur(dicomots)
motsf=mots[:]

#Round
roundmax=6
roun=0
while roun<roundmax:  
    
    if babymode: #Affichage du ou des meilleurs mots
        print('Entre ce mot:')
    else:
        print('Top des mots:')
    [locs,vals]=topn(scores,naff)
    aff_topn(mots, locs, vals)
    
    if babymode:
        mot=mots[locs[0]]
    else:
        mot=scribeM(motsf)
        
    resu=scribeR()
    
    for i in range(len(resu)):
        res=resu[i]
        char=mot[i]
        for j in range(len(mots)):
            #print(mot,char,res,'vs ',mots[j],mots[j][i])
            if res=='v' and char!=mots[j][i]: #Suppression si la lettre verte
                trash=dicomots.pop(mots[j],'') #ne correspond pas
                #print('Je pop pour vert')
            if res=='j' and char not in mots[j]: #Suppression si le mot ne contient
                trash=dicomots.pop(mots[j],'') #pas le char jaune
                #print('Je pop pour jaune non dedans')
            if res=='j' and char==mots[j][i]: #Suppression si le mot contient le char
                trash=dicomots.pop(mots[j],'') #jaune sur la meme place
                #print('Je pop pour jaune au mauvais endroit')
            if res=='g' and char in mots[j]: #Suppression si le mot contient la
                trash=dicomots.pop(mots[j],'') #lettre grise
                #print('Je pop pour gris')
                
    print('\n\n',dicomots,'\n\n')
    roun+=1
    
    [mots,scores]=depaqueteur(dicomots)
    
    if len(mots)<=1:
        print('Y a pu de mots j espere que t as gagne')
        roun=roundmax