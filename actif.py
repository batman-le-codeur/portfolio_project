from abc import ABC, abstractmethod

class Actif(ABC):
    """Classe abstraite représentant un actif financier."""
    
    def __init__(self, nom: str, valeur: float):
        """
        Initialise un actif.
        
        Args:
            nom: Nom de l'actif
            valeur: Valeur actuelle de l'actif
        """
        self._nom = nom          # Single underscore = "protégé" mais accessible
        self._valeur = valeur    # Plus simple pour le débogage
    
    # --- Encapsulation avec @property ---
    @property
    def nom(self) -> str:
        """Retourne le nom de l'actif."""
        return self._nom
    
    @property
    def valeur(self) -> float:
        """Retourne la valeur actuelle."""
        return self._valeur
    
    @valeur.setter
    def valeur(self, nouvelle_valeur: float):
        """Modifie la valeur avec validation."""
        if nouvelle_valeur < 0:
            raise ValueError("La valeur ne peut pas être négative.")
        self._valeur = nouvelle_valeur
    
    @abstractmethod
    def calculer_rendement(self) -> float:
        """Calcule le rendement en pourcentage."""
        pass
    
    def __str__(self) -> str:
        return f"{self._nom}: Valeur = {self._valeur:.2f} €"