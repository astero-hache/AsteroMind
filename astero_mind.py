from random import randint

def difficulte():
    return int(input('\nnombre de termes à deviner :\n'))

nv = difficulte()

###################################################################################

def choix_des_termes():
    combinaison = []
    for x in range(nv):
        combinaison.append(randint(1,9))
    return combinaison

###################################################################################

def saisir_une_liste():
    liste = input('\nentre une suite de nombres séparés par un espace :\n')
    combinaison_saisie = []
    for n in liste.split():
        combinaison_saisie.append(int(n))
    return combinaison_saisie

##################################################################################

def verifie_tentative(combinaison, combinaison_saisie):
    compteur = 0
    for i in range(nv):
        if combinaison[i] == combinaison_saisie[i]:
            compteur += 1
    print("Bien placés :", compteur)

    if compteur == nv:
        return 1
    else:
        return 2

##################################################################################

def master_mind():
    combinaison = choix_des_termes()
    combinaison_saisie = saisir_une_liste()

    while verifie_tentative(combinaison, combinaison_saisie) == 2:
        combinaison_saisie = saisir_une_liste()

    print("\ngg ez")

master_mind()
