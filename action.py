from actif import Actif

class Action(Actif):
    """Représente une action boursière."""
    
    def __init__(self, nom: str, prix_achat: float, prix_actuel: float, 
                 dividende: float, quantite: int):
        """
        Initialise une action.
        
        Args:
            nom: Nom de l'action (ex: 'AAPL')
            prix_achat: Prix unitaire à l'achat
            prix_actuel: Prix unitaire actuel
            dividende: Dividende annuel par action
            quantite: Nombre d'actions détenues
        """
        valeur_totale = prix_actuel * quantite
        super().__init__(nom, valeur_totale)
        self._prix_achat = prix_achat
        self._prix_actuel = prix_actuel
        self._dividende = dividende
        self._quantite = quantite
    
    # --- Accesseurs ---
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
        # Mise à jour automatique de la valeur totale
        self._valeur = nouveau_prix * self._quantite
    
    @property
    def dividende(self) -> float:
        return self._dividende
    
    @property
    def quantite(self) -> int:
        return self._quantite
    
    @quantite.setter
    def quantite(self, nouvelle_quantite: int):
        if nouvelle_quantite < 0:
            raise ValueError("La quantité ne peut pas être négative.")
        self._quantite = nouvelle_quantite
        self._valeur = self._prix_actuel * nouvelle_quantite
    
    def calculer_rendement(self) -> float:
        """Calcule le rendement en pourcentage (variation + dividendes)."""
        capital_investi = self._prix_achat * self._quantite
        
        if capital_investi == 0:
            return 0.0
        
        gain_capital = (self._prix_actuel - self._prix_achat) * self._quantite
        gain_dividende = self._dividende * self._quantite
        gain_total = gain_capital + gain_dividende
        
        rendement = (gain_total / capital_investi) * 100
        return rendement
    
    def __str__(self) -> str:
        return (f"Action {self._nom}: {self._quantite} x {self._prix_actuel:.2f} € "
                f"(Achat: {self._prix_achat:.2f} €) | Valeur: {self._valeur:.2f} €")