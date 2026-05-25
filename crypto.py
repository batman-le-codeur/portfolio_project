from actif import Actif

class Crypto(Actif):
    """Représente une cryptomonnaie."""
    
    def __init__(self, nom: str, prix_achat: float, prix_actuel: float, quantite: float):
        """
        Initialise une cryptomonnaie.
        
        Args:
            nom: Nom de la crypto (ex: 'BTC')
            prix_achat: Prix unitaire à l'achat
            prix_actuel: Prix unitaire actuel
            quantite: Quantité détenue (peut être fractionnaire)
        """
        valeur_totale = prix_actuel * quantite
        super().__init__(nom, valeur_totale)
        self._prix_achat = prix_achat
        self._prix_actuel = prix_actuel
        self._quantite = quantite
    
    @property
    def prix_achat(self) -> float:
        return self._prix_achat
    
    @property
    def prix_actuel(self) -> float:
        return self._prix_actuel
    
    @prix_actuel.setter
    def prix_actuel(self, nouveau_prix: float):
        if nouveau_prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        self._prix_actuel = nouveau_prix
        self._valeur = nouveau_prix * self._quantite
    
    @property
    def quantite(self) -> float:
        return self._quantite
    
    @quantite.setter
    def quantite(self, nouvelle_quantite: float):
        if nouvelle_quantite < 0:
            raise ValueError("La quantité ne peut pas être négative.")
        self._quantite = nouvelle_quantite
        self._valeur = self._prix_actuel * nouvelle_quantite
    
    def calculer_rendement(self) -> float:
        """Calcule le rendement en pourcentage (volatilité pure)."""
        capital_investi = self._prix_achat * self._quantite
        
        if capital_investi == 0:
            return 0.0
        
        gain_volatilite = (self._prix_actuel - self._prix_achat) * self._quantite
        rendement = (gain_volatilite / capital_investi) * 100
        return rendement
    
    def __str__(self) -> str:
        return (f"Crypto {self._nom}: {self._quantite:.6f} x {self._prix_actuel:.2f} € "
                f"(Achat: {self._prix_achat:.2f} €) | Valeur: {self._valeur:.2f} €")