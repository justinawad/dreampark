class Borne_Ticket:
    """
    Borne de ticket et de paiement.
    
    Auteurs : Justin awad
    
    Méthodes:
        délivrerTicket(c: Client) -> string
        proposerServices() -> string
        proposerAbonnements(c: Client, p: Parking) -> string
        récupérerInfoCarte(c: Client) -> string
        proposerTypePaiement() -> string
    """

    def délivrerTicket(self, c) -> str:
        """
        Délivre un ticket au client.
        """
        pass

    def proposerServices(self) -> str:
        """
        Propose les services disponibles.
        """
        pass  

    def proposerAbonnements(self, c, p) -> str:
        """
        Propose des offres d'abonnement au client.
        
        Préconditions:
            - c est une instance valide de Client.
            - p est une instance valide de Parking.
            
        Postconditions:
            - Retourne une chaîne listant les abonnements disponibles.
        """
        pass
        
    
    def récupérerInfoCarte(self, c) -> str:
        """
        Simule la lecture des informations de la carte bancaire du client.
        
        Préconditions:
            - c est une instance valide de Client.
            
        Postconditions:
            - Retourne une chaîne masquée (ex: "****1234") ou un message de confirmation.
        """
        pass  

    def proposerTypePaiement(self) -> str:
        """
        Affiche les modes de paiement acceptés (espèces, CB).
        
        Postconditions:
            - Retourne une chaîne comme "Modes de paiement : Espèces, Carte Bancaire".
        """
        pass
