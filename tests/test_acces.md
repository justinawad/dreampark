### test pour la class acces

## test_actionnerCamera(c)

# premier cas : les donner du vehicule sont valide

input : client avec une voiture (exp. hauteur = 1.5 , longueur = 4.2 , immat="AB-123-CD")  
output : retourne un objet contenant ces 3 données

## test_actionnerPanneau(p)

# premier Cas : Parking avec 3 places libres

- Input : parking p avec nbPlacesLibres = 3
- **Output** : retourne "Places disponibles : 3

# deuxieme Cas : Parking plein

- Input : parking p avec nbPlacesLibres = 0
- Output: retourne "Parking complet"

## test_lancerProcedureEntree(c)

# Cas 1 : Entrée réussie

- Input : client c avec véhicule compatible
- Output : retourne un message de confirmation avec numéro de place et ticket

# Cas 2 : Parking plein

- Input : client c, parking plein
- Output : retourne "Impossible de stationner – Parking complet"
