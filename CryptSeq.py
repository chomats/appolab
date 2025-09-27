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

envoyer("login " + login + " " + mdp)

from collections import deque

envoyer("load crypteSeq")
ENC="hasta la victoria siempre"
TXT=""

while ENC !="":
    C=ENC[-1]
    ENC=ENC[:-1]
    X=ord(C)%8
    if len(TXT)>X:
        while X>0:
            TXT=TXT[-1]+TXT
            TXT=TXT[:-1]
            X-=1
    TXT=C+TXT
    

DEC=deque([])
Seq=deque([])

k=0 #compteur du texte initial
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
envoyer(DECstr)
print(DECstr)



# on envoie des chaînes de caractères prédéfinies au serveur



print ("Fin d'envoi des messages.")
print ("Pour envoyer d'autres lignes, ajouter des appels à la fonction `envoyer`")
deconnexion()
print ("Fin de la connection au serveur")


