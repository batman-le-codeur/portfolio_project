from typing import List, Dict, Any
from actif import Actif
from action import Action
from obligation import Obligation
from crypto import Crypto
import json
from datetime import datetime

class Portefeuille:
    """Représente un portefeuille d'investissement contenant plusieurs actifs."""
    
    def __init__(self, nom: str = "Mon Portefeuille"):
        """Initialise un portefeuille vide."""
        self._nom = nom
        self._actifs: List[Actif] = []
    
    @property
    def nom(self) -> str:
        return self._nom
    
    @nom.setter
    def nom(self, nouveau_nom: str):
        self._nom = nouveau_nom
    
    @property
    def actifs(self) -> List[Actif]:
        """Retourne une copie de la liste des actifs."""
        return self._actifs.copy()
    
    def ajouter_actif(self, actif: Actif):
        """Ajoute un actif au portefeuille."""
        if not isinstance(actif, Actif):
            raise TypeError("Seuls les objets de type Actif peuvent être ajoutés.")
        self._actifs.append(actif)
        print(f"  ✓ {actif.nom} ajouté au portefeuille.")
    
    def supprimer_actif(self, nom: str) -> bool:
        """Supprime un actif par son nom."""
        for actif in self._actifs:
            if actif.nom == nom:
                self._actifs.remove(actif)
                print(f"  ✓ {nom} supprimé du portefeuille.")
                return True
        print(f"  ✗ Actif '{nom}' introuvable.")
        return False
    
    def calculer_valeur_totale(self) -> float:
        """Calcule la valeur totale actuelle du portefeuille."""
        return sum(actif.valeur for actif in self._actifs)
    
    def calculer_valeur_investie(self) -> float:
        """Calcule le montant total investi (prix d'achat)."""
        total = 0.0
        for actif in self._actifs:
            if isinstance(actif, Action):
                total += actif.prix_achat * actif.quantite
            elif isinstance(actif, Crypto):
                total += actif.prix_achat * actif.quantite
            elif isinstance(actif, Obligation):
                total += actif.valeur_nominale
        return total
    
    def calculer_rendement_global(self) -> float:
        """Calcule le rendement global en pourcentage."""
        valeur_totale = self.calculer_valeur_totale()
        valeur_investie = self.calculer_valeur_investie()
        
        if valeur_investie == 0:
            return 0.0
        
        gain_total = valeur_totale - valeur_investie
        rendement = (gain_total / valeur_investie) * 100
        return rendement
    
    def simuler_variation(self, pourcentage: float):
        """Simule une variation de marché sur tous les actifs."""
        facteur = 1 + (pourcentage / 100)
        
        for actif in self._actifs:
            if isinstance(actif, (Action, Crypto)):
                # Pour les actions et cryptos, on ajuste le prix actuel
                if hasattr(actif, 'prix_actuel'):
                    actif.prix_actuel = round(actif.prix_actuel * facteur, 2)
        
        print(f"\n  >>> Simulation : variation de marché de {pourcentage:+.1f}% appliquée.")
    
    # ==================== NOUVEAU : SAUVEGARDE JSON AMÉLIORÉE ====================
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convertit le portefeuille en dictionnaire (pour JSON).
        C'est plus clair et plus facile à maintenir.
        """
        data = {
            "nom": self._nom,
            "date_creation": datetime.now().isoformat(),
            "version": "1.0",
            "actifs": []
        }
        
        for actif in self._actifs:
            if isinstance(actif, Action):
                data["actifs"].append({
                    "type": "Action",
                    "nom": actif.nom,
                    "prix_achat": actif.prix_achat,
                    "prix_actuel": actif.prix_actuel,
                    "dividende": actif.dividende,
                    "quantite": actif.quantite
                })
            elif isinstance(actif, Obligation):
                data["actifs"].append({
                    "type": "Obligation",
                    "nom": actif.nom,
                    "valeur_nominale": actif.valeur_nominale,
                    "taux_interet": actif.taux_interet,
                    "duree": actif.duree
                })
            elif isinstance(actif, Crypto):
                data["actifs"].append({
                    "type": "Crypto",
                    "nom": actif.nom,
                    "prix_achat": actif.prix_achat,
                    "prix_actuel": actif.prix_actuel,
                    "quantite": actif.quantite
                })
        
        return data
    
    def sauvegarder_json(self, fichier: str = "portefeuille.json") -> bool:
        """
        Sauvegarde le portefeuille dans un fichier JSON.
        
        Args:
            fichier: Chemin du fichier de sauvegarde
        
        Returns:
            True si sauvegarde réussie, False sinon
        """
        try:
            data = self.to_dict()
            with open(fichier, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"  ✅ Portefeuille sauvegardé dans '{fichier}'")
            print(f"     📁 {len(data['actifs'])} actifs enregistrés")
            return True
        except Exception as e:
            print(f"  ❌ Erreur lors de la sauvegarde : {e}")
            return False
    
    @classmethod
    def charger_json(cls, fichier: str = "portefeuille.json"):
        """
        Charge un portefeuille depuis un fichier JSON.
        
        Args:
            fichier: Chemin du fichier à charger
        
        Returns:
            Portefeuille chargé ou None si erreur
        """
        import os
        if not os.path.exists(fichier):
            print(f"  ⚠️ Fichier '{fichier}' introuvable.")
            return None
        
        try:
            with open(fichier, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Créer le portefeuille
            portefeuille = cls(data.get("nom", "Portefeuille chargé"))
            
            # Reconstruire chaque actif
            for actif_data in data.get("actifs", []):
                type_actif = actif_data["type"]
                
                if type_actif == "Action":
                    actif = Action(
                        nom=actif_data["nom"],
                        prix_achat=actif_data["prix_achat"],
                        prix_actuel=actif_data["prix_actuel"],
                        dividende=actif_data["dividende"],
                        quantite=actif_data["quantite"]
                    )
                elif type_actif == "Obligation":
                    actif = Obligation(
                        nom=actif_data["nom"],
                        valeur_nominale=actif_data["valeur_nominale"],
                        taux_interet=actif_data["taux_interet"],
                        duree=actif_data["duree"]
                    )
                elif type_actif == "Crypto":
                    actif = Crypto(
                        nom=actif_data["nom"],
                        prix_achat=actif_data["prix_achat"],
                        prix_actuel=actif_data["prix_actuel"],
                        quantite=actif_data["quantite"]
                    )
                else:
                    continue  # Type inconnu, on ignore
                
                portefeuille._actifs.append(actif)
            
            print(f"  ✅ Portefeuille chargé depuis '{fichier}'")
            print(f"     📁 {len(portefeuille._actifs)} actifs chargés")
            return portefeuille
            
        except Exception as e:
            print(f"  ❌ Erreur lors du chargement : {e}")
            return None
    
    def afficher_resume(self):
        """Affiche un résumé clair et coloré du portefeuille."""
        print("\n" + "=" * 65)
        print(f"  📊 RAPPORT DU PORTEFEUILLE : {self._nom}")
        print("=" * 65)
        
        if not self._actifs:
            print("\n  📭 Portefeuille vide. Ajoutez des actifs !")
            return
        
        # Calculs
        valeur_totale = self.calculer_valeur_totale()
        valeur_investie = self.calculer_valeur_investie()
        gain_total = valeur_totale - valeur_investie
        rendement_global = self.calculer_rendement_global()
        
        # Affichage synthétique
        print(f"\n  📌 Nombre d'actifs : {len(self._actifs)}")
        print(f"  💰 Capital investi : {valeur_investie:,.2f} €")
        print(f"  📈 Valeur actuelle : {valeur_totale:,.2f} €")
        
        # Affichage du gain avec couleur (texte)
        if gain_total >= 0:
            print(f"  🟢 Gain/Perte : +{gain_total:,.2f} €")
            print(f"  🟢 Rendement : +{rendement_global:.2f}%")
        else:
            print(f"  🔴 Gain/Perte : {gain_total:,.2f} €")
            print(f"  🔴 Rendement : {rendement_global:.2f}%")
        
        # Détail par actif
        print("\n  " + "─" * 55)
        print("  📋 DÉTAIL PAR ACTIF :")
        print("  " + "─" * 55)
        
        for actif in self._actifs:
            type_actif = type(actif).__name__
            rendement = actif.calculer_rendement()
            symbole = "🟢" if rendement >= 0 else "🔴"
            print(f"  {symbole} {actif.nom:<12} | {type_actif:<10} | "
                  f"Rendement: {rendement:>6.2f}% | Valeur: {actif.valeur:>10,.2f} €")
        
        print("=" * 65 + "\n")
    
    def __str__(self) -> str:
        return f"Portefeuille '{self._nom}' : {len(self._actifs)} actif(s), Valeur: {self.calculer_valeur_totale():,.2f} €"
    
    def __len__(self) -> int:
        return len(self._actifs)