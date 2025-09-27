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

# on envoie des chaînes de caractères prédéfinies au serveur
envoyer("login " + login + " " + mdp)




Rep1=envoyerRecevoir("load OneMillion")


def BOP(ENC):  #BayOfPigs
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
    return TXT

Trad1=BOP(Rep1)

print(Trad1)

Rep2=envoyerRecevoir("help")


print ("Fin d'envoi des messages.")
print ("Pour envoyer d'autres lignes, ajouter des appels à la fonction `envoyer`")
deconnexion()
print ("Fin de la connection au serveur")


