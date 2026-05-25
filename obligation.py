from actif import Actif

class Obligation(Actif):
    """Représente une obligation."""
    
    def __init__(self, nom: str, valeur_nominale: float, taux_interet: float, 
                 duree: int):
        """
        Initialise une obligation.
        
        Args:
            nom: Nom de l'obligation
            valeur_nominale: Valeur nominale (capital investi)
            taux_interet: Taux d'intérêt annuel en % (ex: 5 pour 5%)
            duree: Durée restante en années
        """
        super().__init__(nom, valeur_nominale)
        self._valeur_nominale = valeur_nominale
        self._taux_interet = taux_interet
        self._duree = duree
    
    @property
    def valeur_nominale(self) -> float:
        return self._valeur_nominale
    
    @property
    def taux_interet(self) -> float:
        return self._taux_interet
    
    @property
    def duree(self) -> int:
        return self._duree
    
    def calculer_rendement(self) -> float:
        """Calcule le rendement en pourcentage (intérêts cumulés)."""
        if self._valeur_nominale == 0:
            return 0.0
        
        interets_totaux = self._valeur_nominale * (self._taux_interet / 100) * self._duree
        rendement = (interets_totaux / self._valeur_nominale) * 100
        return rendement
    
    def __str__(self) -> str:
        return (f"Obligation {self._nom}: Nominale={self._valeur_nominale:.2f} €, "
                f"Taux={self._taux_interet:.1f}%, Durée={self._duree} ans | "
                f"Valeur: {self._valeur:.2f} €")