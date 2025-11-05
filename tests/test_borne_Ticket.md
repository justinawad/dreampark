# Tests pour la classe Borne_Ticket

## délivrerTicket(c)

### Cas 1 : Client occasionnel valide

- Input : client avec immatriculation "AB-123-CD"
- Output : chaîne contenant un ID de ticket et une place (ex: "Ticket #T789 – Place P5-L2")

## test_proposerServices()

### Cas 1 : Appel normal

- Input : aucun
- Output: chaîne non vide listant les services (ex: "Services : Livraison, Entretien")

## test_proposerAbonnements(c, p)

### Cas 1 : Parking avec abonnements disponibles

- Input : client + parking
- Output : liste des offres (ex: "Pack Garanti : 50€/mois")

## test_récupérerInfoCarte(c)

### Cas 1 : Carte valide

- Input : client avec carte
- Output : chaîne masquée (ex: "\*\*\*\*5678")

## test_proposerTypePaiement()

### Cas 1 : Appel normal

- Input : aucun
- Output : "Modes de paiement : Espèces, Carte Bancaire"
