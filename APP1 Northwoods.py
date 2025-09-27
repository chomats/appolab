#!/usr/bin/env python3

from lib.Network import *

# Affiche les messages échangés avec le serveur.
# Mettre à `False` pour désactiver.
show_messages(True)

print("Bienvenue dans le client tutoriel d'AppoLab !")

connexion("im2ag-appolab.u-ga.fr")

# modifiez les lignes ci-dessous en mettant vos identifiants et mot de passe.
# /!\ login doit être une `string` (et non un `int`)
login = "12309202"
mdp = "BLOHORN"

from collections import deque

envoyer("login " + login + " " + mdp)
envoyer("load Northwoods")
ENC=envoyerRecevoir("start")
TXT=""
#haisoehtoh cohilmporctsve


L=envoyerRecevoir(DECstr)
L=L[83:]


DEC=deque([])
Seq=deque([])

for c in L:
    if not c in Seq:
        Seq.append(c)
        DEC.append(c)
    else:
        j=Seq.index(c)
        if j==len(Seq)-1:
            DEC.append(Seq[0])
            Seq.append(Seq[0])
            Seq.remove(Seq[0])
            
        else:
            DEC.append(Seq[j+1])
            Seq.append(Seq[j+1])
            Seq.remove(Seq[j+1])
DECstr=""
for n in DEC:
    if n!=0:
        DECstr=DECstr+n

print(DECstr)


# on envoie des chaînes de caractères prédéfinies au serveur

TXT="hasta la victoria siempre"
for c in TXT:
    if not c in Seq:
        Seq.append(c)
        DEC.append(c)
    else:
        i=Seq.index(c)
        if i==0:
            DEC.append(Seq[-1])
        else:
            DEC.append(Seq[i-1])
        Seq.remove(c)
        Seq.append(c)

DECstr=""
for n in DEC:
    if n!=0:
        DECstr=DECstr+n
print(DECstr)




envoyer("haisoehtoh cohilmporctsve")

print ("Fin d'envoi des messages.")
print ("Pour envoyer d'autres lignes, ajouter des appels à la fonction `envoyer`")
deconnexion()
print ("Fin de la connection au serveur")


