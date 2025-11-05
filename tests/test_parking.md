### test pour la class de Parking

## test_rechercherPlace(v) :

# premier cas : il ya une place dispo et compatible avec le vehicule

- input : une voiture de hauteur=1.5m, longueur=4.2m  
  et une place libre de hauteur=2.0m, longueur=5.0m

- output : la méthode retourne cette place

# deuxième cas : le parking est plein (aucune place libre)

- output : la methode retourne 'None'

### Cas 3 : Véhicule trop grand pour les place disoponible

- input : voiture (hauteur=2.5m, longueur=6.0m),  
  toutes les places max = hauteur=2.0m, longueur=5.0m

- output : la méthode retourne 'None'

## test_addabonement(ab) :

- input : un objet "Abonnement "correctement initialisé
- output : l’abonnement est ajouté à la liste d'abonement interne du parking
