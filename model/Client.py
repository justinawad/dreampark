class Client:
    """
    Représente un client du parking.
    
    Auteurs : Justin awad 
    
    Attributs:
        nom: string
        adresse: string
        estAbonne: bool
        estSuperAbonne: bool
        nbFrequentations: int
    """

    def __init__(self, nom: str, adresse: str = None):
        """
        Initialise un client occasionnel.
        
        Postconditions:
            - estAbonne == False
        """
        pass

    def demanderEntretien(self, date: int, heure: int, adresse: str) -> str:
        """
        Demande un entretien pour son véhicule.
        """
        pass