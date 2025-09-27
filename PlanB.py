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

envoyer("load planB")
texte=envoyerRecevoir("help")



def clé(mot): #Fonction qui trouve la clé du code césar.
    L1=mot[0]
    return (ord(L1)-ord('C'))%26 #On sait que la première lettre est un 'C' majuscule.
    
def cesar(phrase,a=1): #a vaut 1 ou -1 pour pouvoir coder et décoder
    D=a*clé(texte)
    DCD=""
    for i in phrase :
        if 0<=ord(i)-ord('A')<=26 :
            j= chr((ord(i)-ord('A')+D)%26+ord('A'))
        elif 0<=ord(i)-ord('a')<=26 :
            j= chr((ord(i)-ord('a')+D)%26+ord('a'))
        else :
            j=i
        DCD=DCD+j
    return DCD


def cesarinverse(phrase):
    return cesar(phrase,-1)

print(cesarinverse(texte))
envoyer("start")
Rep1=envoyerRecevoir(cesarinverse("hasta la revolucion"))
print(cesarinverse(Rep1))
envoyer("5402 2586 9910 4327")

#CODES : 5402 2586 9910 4327



print ("Fin d'envoi des messages.")
print ("Pour envoyer d'autres lignes, ajouter des appels à la fonction `envoyer`")
deconnexion()
print ("Fin de la connection au serveur")


