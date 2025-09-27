Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#!/usr/bin/env python3

from lib.Network import *

# Affiche les messages échangés avec le serveur.
# Mettre à `False` pour désactiver.
show_messages(True)

... print("Bienvenue dans le client tutoriel d'AppoLab !")
... 
... connexion("im2ag-appolab.u-ga.fr")
... 
... # modifiez les lignes ci-dessous en mettant vos identifiants et mot de passe.
... # /!\ login doit être une `string` (et non un `int`)
... login = "12309202"
... mdp = "BLOHORN"
... 
... # on envoie des chaînes de caractères prédéfinies au serveur
... envoyer("login " + login + " " + mdp)
... envoyer("load tutorielFORT")
... 
... envoyer("depart")
... r= envoyerRecevoir("Bonjour monsieur le hacker du DLST ?")
... print("il ma répondu: ", r)
... envoyer('OK')
... envoyer("OUI")
... envoyer("CHATEAU FORT")
... envoyer("KIKI LIKIKI LIKIKIKI LILILI KIKIKI")
... texte=envoyerRecevoir("MAIS ARRETEZ DE CRIER !")
... 
... while type(texte) == str :
...     tM=""
...     for i in texte:
...         if 'a'<= i <='z':
...             tM=tM+(chr(ord(i)-ord('a')+ord('A')))
...         else :
...             tM=tM + i
...     texte=envoyerRecevoir (tM)
...     
... 
... print ("Fin d'envoi des messages.")
... print ("Pour envoyer d'autres lignes, ajouter des appels à la fonction `envoyer`")
... deconnexion()
... print ("Fin de la connection au serveur")
... 
... 
