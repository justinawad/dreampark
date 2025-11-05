class Acces:
    """
    Représente un accès du parking (avec caméra, borne, téléporteur).
    
    Auteurs : Justin awad
    
    Attributs:
        maCamera: Camera
        maBorne: Borne_Ticket
        TeEntre: Teleporteur
        TeSortie: Teleporteur
    """

    def actionnerCamera(self, c) :
        """
        c est une intance du client 
        Déclenche la caméra pour capturer les données du véhicule. 
        et puis renvois les donnees du véhicule
        """
        pass

    def actionnerPanneau(self, p) -> str:
        """
        p represent une instance du parcking .
        Met à jour le panneau d affichage. 
        et renvois un message de nombre de place dispo  ou si  il n ya pas de place

        """
        pass

    def lancerProcedureEntree(self, c) -> str:
        """
        Lance la procédure d entrée complète.
        """
        pass