"""
TP 2 : Système de Gestion de Portefeuille d'Investissement
============================================================
Application interactive avec sauvegarde JSON permanente.
"""

import os
import sys
from action import Action
from obligation import Obligation
from crypto import Crypto
from portefeuille import Portefeuille

# Constantes
FICHIER_SAUVEGARDE = "mon_portefeuille.json"

# Portefeuille global
mon_portefeuille = None


def effacer_ecran():
    """Efface l'écran pour une meilleure lisibilité."""
    os.system('cls' if os.name == 'nt' else 'clear')


def afficher_logo():
    """Affiche un logo sympa."""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     ██████╗  ██████╗ ██████╗ ████████╗███████╗ ██████╗      ║
    ║     ██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝██╔═══██╗     ║
    ║     ██████╔╝██║   ██║██████╔╝   ██║   █████╗  ██║   ██║     ║
    ║     ██╔═══╝ ██║   ██║██╔══██╗   ██║   ██╔══╝  ██║   ██║     ║
    ║     ██║     ╚██████╔╝██║  ██║   ██║   ██║     ╚██████╔╝     ║
    ║     ╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝      ╚═════╝      ║
    ║                                                              ║
    ║              GESTION DE PORTEFEUILLE D'INVESTISSEMENT        ║
    ║                         TP 2 - POO Python                    ║
    ╚══════════════════════════════════════════════════════════════╝
    """)


def afficher_menu():
    """Affiche le menu principal."""
    print("\n" + "─" * 55)
    print("  📋 MENU PRINCIPAL")
    print("─" * 55)
    
    if mon_portefeuille:
        print(f"  🔵 Portefeuille actif : {mon_portefeuille.nom}")
        print(f"     {len(mon_portefeuille)} actif(s) - {mon_portefeuille.calculer_valeur_totale():,.2f} €")
    else:
        print("  ⚪ Aucun portefeuille chargé")
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │  1. 🆕  Créer un nouveau portefeuille                   │")
    print("  │  2. ➕  Ajouter un actif                                │")
    print("  │  3. ➖  Supprimer un actif                              │")
    print("  │  4. 📊  Afficher le rapport détaillé                    │")
    print("  │  5. 📈  Simuler une variation de marché                 │")
    print("  │  6. 💾  Sauvegarder (JSON)                              │")
    print("  │  7. 📂  Charger depuis JSON                             │")
    print("  │  8. 🎮  Lancer la démo                                 │")
    print("  │  9. ❓  Explications POO                               │")
    print("  │  0. 🚪  Quitter                                         │")
    print("  └────────────────────────────────────────────────────────┘")
    print()


def saisir_nombre(message, min_val=0):
    """Saisie sécurisée d'un nombre."""
    while True:
        try:
            valeur = input(message).strip().replace(",", ".")
            if not valeur:
                return None
            nombre = float(valeur)
            if nombre < min_val:
                print(f"  ⚠️ La valeur doit être >= {min_val}")
                continue
            return nombre
        except ValueError:
            print("  ⚠️ Veuillez entrer un nombre valide")


def saisir_entier(message, min_val=0):
    """Saisie sécurisée d'un entier."""
    while True:
        try:
            valeur = input(message).strip()
            if not valeur:
                return None
            entier = int(valeur)
            if entier < min_val:
                print(f"  ⚠️ La valeur doit être >= {min_val}")
                continue
            return entier
        except ValueError:
            print("  ⚠️ Veuillez entrer un nombre entier")


def creer_portefeuille():
    """Crée un nouveau portefeuille."""
    global mon_portefeuille
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                   🆕 CRÉER UN PORTEFEUILLE              │")
    print("  └────────────────────────────────────────────────────────┘")
    
    nom = input("\n  Nom du portefeuille : ").strip()
    if not nom:
        nom = "Mon Portefeuille"
    
    mon_portefeuille = Portefeuille(nom)
    print(f"\n  ✅ Portefeuille '{nom}' créé avec succès !")
    input("\n  Appuyez sur Entrée pour continuer...")


def ajouter_action():
    """Ajoute une action au portefeuille."""
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                   📈 AJOUTER UNE ACTION                │")
    print("  └────────────────────────────────────────────────────────┘")
    
    nom = input("\n  Symbole (ex: AAPL, TSLA) : ").strip().upper()
    if not nom:
        print("  ⚠️ Le nom est obligatoire")
        return
    
    prix_achat = saisir_nombre("  Prix d'achat (€) : ", 0.01)
    if prix_achat is None:
        return
    
    prix_actuel = saisir_nombre("  Prix actuel (€) : ", 0)
    if prix_actuel is None:
        return
    
    dividende = saisir_nombre("  Dividende annuel (€) : ", 0)
    if dividende is None:
        dividende = 0
    
    quantite = saisir_entier("  Quantité : ", 1)
    if quantite is None:
        return
    
    action = Action(nom, prix_achat, prix_actuel, dividende, quantite)
    mon_portefeuille.ajouter_actif(action)
    print(f"\n  ✅ {nom} a été ajouté au portefeuille !")


def ajouter_obligation():
    """Ajoute une obligation."""
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                   📜 AJOUTER UNE OBLIGATION             │")
    print("  └────────────────────────────────────────────────────────┘")
    
    nom = input("\n  Nom de l'obligation : ").strip()
    if not nom:
        print("  ⚠️ Le nom est obligatoire")
        return
    
    valeur_nom = saisir_nombre("  Valeur nominale (€) : ", 1)
    if valeur_nom is None:
        return
    
    taux = saisir_nombre("  Taux d'intérêt (%) : ", 0)
    if taux is None:
        return
    
    duree = saisir_entier("  Durée (années) : ", 1)
    if duree is None:
        return
    
    obligation = Obligation(nom, valeur_nom, taux, duree)
    mon_portefeuille.ajouter_actif(obligation)
    print(f"\n  ✅ {nom} a été ajouté au portefeuille !")


def ajouter_crypto():
    """Ajoute une cryptomonnaie."""
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                    ₿ AJOUTER UNE CRYPTO                 │")
    print("  └────────────────────────────────────────────────────────┘")
    
    nom = input("\n  Symbole (ex: BTC, ETH) : ").strip().upper()
    if not nom:
        print("  ⚠️ Le nom est obligatoire")
        return
    
    prix_achat = saisir_nombre("  Prix d'achat (€) : ", 0.0001)
    if prix_achat is None:
        return
    
    prix_actuel = saisir_nombre("  Prix actuel (€) : ", 0)
    if prix_actuel is None:
        return
    
    quantite = saisir_nombre("  Quantité : ", 0.00000001)
    if quantite is None:
        return
    
    crypto = Crypto(nom, prix_achat, prix_actuel, quantite)
    mon_portefeuille.ajouter_actif(crypto)
    print(f"\n  ✅ {nom} a été ajouté au portefeuille !")


def ajouter_actif():
    """Menu d'ajout d'actif."""
    global mon_portefeuille
    if mon_portefeuille is None:
        print("\n  ⚠️ Veuillez d'abord créer un portefeuille (option 1)")
        input("\n  Appuyez sur Entrée...")
        return
    
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                  ➕ AJOUTER UN ACTIF                    │")
    print("  └────────────────────────────────────────────────────────┘")
    print("""
      📈 1. Action (boursière)
      📜 2. Obligation
      ₿  3. Cryptomonnaie
      🔙 0. Retour
    """)
    
    choix = input("  Votre choix : ").strip()
    
    if choix == "1":
        ajouter_action()
    elif choix == "2":
        ajouter_obligation()
    elif choix == "3":
        ajouter_crypto()
    
    input("\n  Appuyez sur Entrée pour continuer...")


def supprimer_actif():
    """Supprime un actif du portefeuille."""
    global mon_portefeuille
    if not mon_portefeuille or len(mon_portefeuille) == 0:
        print("\n  ⚠️ Aucun actif à supprimer")
        input("\n  Appuyez sur Entrée...")
        return
    
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                  ➖ SUPPRIMER UN ACTIF                  │")
    print("  └────────────────────────────────────────────────────────┘")
    
    print("\n  Actifs dans le portefeuille :\n")
    for actif in mon_portefeuille.actifs:
        print(f"     • {actif.nom} ({type(actif).__name__}) - {actif.valeur:.2f} €")
    
    nom = input("\n  Nom de l'actif à supprimer : ").strip().upper()
    if nom:
        reponse = input(f"  Confirmer la suppression de '{nom}' ? (o/n) : ").lower()
        if reponse in ('o', 'oui', 'y', 'yes'):
            mon_portefeuille.supprimer_actif(nom)
    
    input("\n  Appuyez sur Entrée pour continuer...")


def afficher_rapport():
    """Affiche le rapport détaillé."""
    global mon_portefeuille
    if not mon_portefeuille:
        print("\n  ⚠️ Aucun portefeuille chargé")
        input("\n  Appuyez sur Entrée...")
        return
    
    effacer_ecran()
    afficher_logo()
    mon_portefeuille.afficher_resume()
    input("\n  Appuyez sur Entrée pour continuer...")


def simuler_marche():
    """Simule une variation de marché."""
    global mon_portefeuille
    if not mon_portefeuille or len(mon_portefeuille) == 0:
        print("\n  ⚠️ Portefeuille vide ou inexistant")
        input("\n  Appuyez sur Entrée...")
        return
    
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                 📈 SIMULATION DE MARCHÉ                 │")
    print("  └────────────────────────────────────────────────────────┘")
    
    print(f"\n  Valeur actuelle : {mon_portefeuille.calculer_valeur_totale():,.2f} €")
    print(f"  Rendement actuel : {mon_portefeuille.calculer_rendement_global():+.2f}%\n")
    
    print("  Scénarios :")
    print("    1. Marché haussier (+5%)")
    print("    2. Correction (-3%)")
    print("    3. Krach (-10%)")
    print("    4. Bull run (+15%)")
    print("    5. Personnalisé")
    
    choix = input("\n  Votre choix : ").strip()
    
    variations = {
        "1": 5,
        "2": -3,
        "3": -10,
        "4": 15
    }
    
    if choix in variations:
        var = variations[choix]
        mon_portefeuille.simuler_variation(var)
        print(f"\n  ✅ Variation de {var:+.1f}% appliquée")
    elif choix == "5":
        var = saisir_nombre("  Variation (%) : ", -100)
        if var is not None:
            mon_portefeuille.simuler_variation(var)
    
    input("\n  Appuyez sur Entrée pour continuer...")


def sauvegarder():
    """Sauvegarde le portefeuille en JSON."""
    global mon_portefeuille
    if not mon_portefeuille:
        print("\n  ⚠️ Aucun portefeuille à sauvegarder")
        input("\n  Appuyez sur Entrée...")
        return
    
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                  💾 SAUVEGARDE JSON                     │")
    print("  └────────────────────────────────────────────────────────┘")
    
    fichier = input(f"\n  Nom du fichier [{FICHIER_SAUVEGARDE}] : ").strip()
    if not fichier:
        fichier = FICHIER_SAUVEGARDE
    
    if not fichier.endswith('.json'):
        fichier += '.json'
    
    mon_portefeuille.sauvegarder_json(fichier)
    input("\n  Appuyez sur Entrée pour continuer...")


def charger():
    """Charge un portefeuille depuis JSON."""
    global mon_portefeuille
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                  📂 CHARGEMENT JSON                    │")
    print("  └────────────────────────────────────────────────────────┘")
    
    fichier = input(f"\n  Nom du fichier [{FICHIER_SAUVEGARDE}] : ").strip()
    if not fichier:
        fichier = FICHIER_SAUVEGARDE
    
    if not fichier.endswith('.json'):
        fichier += '.json'
    
    portefeuille_charge = Portefeuille.charger_json(fichier)
    if portefeuille_charge:
        mon_portefeuille = portefeuille_charge
    
    input("\n  Appuyez sur Entrée pour continuer...")


def lancer_demo():
    """Lance une démonstration avec des données pré-remplies."""
    global mon_portefeuille
    effacer_ecran()
    afficher_logo()
    
    print("\n  ┌────────────────────────────────────────────────────────┐")
    print("  │                  🎮 MODE DÉMONSTRATION                  │")
    print("  └────────────────────────────────────────────────────────┘")
    
    mon_portefeuille = Portefeuille("Démo Investissement")
    
    # Actions
    mon_portefeuille.ajouter_actif(Action("AAPL", 150, 175, 0.92, 50))
    mon_portefeuille.ajouter_actif(Action("MSFT", 280, 320, 2.48, 30))
    mon_portefeuille.ajouter_actif(Action("TOTAL", 45, 52, 2.80, 100))
    
    # Obligations
    mon_portefeuille.ajouter_actif(Obligation("OAT 2030", 10000, 3.5, 10))
    mon_portefeuille.ajouter_actif(Obligation("Corporate 2028", 5000, 5.0, 7))
    
    # Cryptos
    mon_portefeuille.ajouter_actif(Crypto("BTC", 25000, 35000, 0.5))
    mon_portefeuille.ajouter_actif(Crypto("ETH", 1600, 2100, 5.0))
    
    print("\n  ✅ Portefeuille de démo créé avec 8 actifs !")
    mon_portefeuille.afficher_resume()
    input("\n  Appuyez sur Entrée pour continuer...")


def afficher_explications():
    """Affiche les explications POO demandées."""
    effacer_ecran()
    afficher_logo()
    
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                         📚 EXPLICATIONS POO                          ║
    ╚══════════════════════════════════════════════════════════════════════╝

    ┌─────────────────────────────────────────────────────────────────────┐
    │ 1. POURQUOI UTILISER UNE CLASSE ABSTRAITE ?                         │
    ├─────────────────────────────────────────────────────────────────────┤
    │ • La classe Actif(ABC) définit un CONTRAT : toute sous-classe       │
    │   DOIT implémenter la méthode calculer_rendement().                 │
    │ • Cela garantit que le Portefeuille peut appeler cette méthode      │
    │   sur n'importe quel actif sans vérifier son type.                  │
    │ • Empêche l'instanciation directe de Actif (pas d'actif générique). │
    └─────────────────────────────────────────────────────────────────────┘

    ┌─────────────────────────────────────────────────────────────────────┐
    │ 2. OÙ OBSERVE-T-ON LE POLYMORPHISME ?                               │
    ├─────────────────────────────────────────────────────────────────────┤
    │ • Dans calculer_rendement_global() : la même instruction            │
    │   "actif.calculer_rendement()" donne des résultats différents       │
    │   selon que l'actif est une Action, Obligation ou Crypto.           │
    │ • Dans la liste _actifs qui peut contenir n'importe quel type       │
    │   dérivé de Actif.                                                  │
    └─────────────────────────────────────────────────────────────────────┘

    ┌─────────────────────────────────────────────────────────────────────┐
    │ 3. EN QUOI L'ENCAPSULATION PROTÈGE LES DONNÉES ?                    │
    ├─────────────────────────────────────────────────────────────────────┤
    │ • Les attributs sont protégés avec _ (convention)                   │
    │ • Les @property permettent de contrôler l'accès :                   │
    │   - Validation des valeurs (pas de prix négatif)                    │
    │   - Mise à jour automatique (prix_actuel → recalcule valeur)        │
    │   - Lecture seule pour certains attributs                           │
    └─────────────────────────────────────────────────────────────────────┘

    ┌─────────────────────────────────────────────────────────────────────┐
    │ 4. COMMENT RENDRE LE SYSTÈME EXTENSIBLE ?                           │
    ├─────────────────────────────────────────────────────────────────────┤
    │ • Pour ajouter un ETF : class ETF(Actif) avec sa propre méthode     │
    │   calculer_rendement()                                              │
    │ • Aucune modification du code existant (Open/Closed Principle)      │
    │ • Le portefeuille accepte automatiquement tout nouvel actif         │
    │ • Possibilité d'utiliser le Design Pattern Factory pour centraliser │
    │   la création des actifs                                            │
    └─────────────────────────────────────────────────────────────────────┘
    """)
    
    input("\n  Appuyez sur Entrée pour continuer...")


def main():
    """Fonction principale."""
    global mon_portefeuille
    
    # Tentative de chargement automatique
    if os.path.exists(FICHIER_SAUVEGARDE):
        print("\n  💾 Une sauvegarde existe. Chargement automatique...")
        mon_portefeuille = Portefeuille.charger_json(FICHIER_SAUVEGARDE)
    
    while True:
        effacer_ecran()
        afficher_logo()
        afficher_menu()
        
        choix = input("  👉 Votre choix : ").strip()
        
        if choix == "1":
            creer_portefeuille()
        elif choix == "2":
            ajouter_actif()
        elif choix == "3":
            supprimer_actif()
        elif choix == "4":
            afficher_rapport()
        elif choix == "5":
            simuler_marche()
        elif choix == "6":
            sauvegarder()
        elif choix == "7":
            charger()
        elif choix == "8":
            lancer_demo()
        elif choix == "9":
            afficher_explications()
        elif choix == "0":
            # Sauvegarde automatique avant de quitter
            if mon_portefeuille and len(mon_portefeuille) > 0:
                print("\n  💾 Sauvegarde automatique avant fermeture...")
                mon_portefeuille.sauvegarder_json(FICHIER_SAUVEGARDE)
            
            effacer_ecran()
            afficher_logo()
            print("\n  👋 Merci d'avoir utilisé Gestion de Portefeuille !\n")
            sys.exit(0)
        else:
            print("\n  ⚠️ Choix invalide")
            input("  Appuyez sur Entrée...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  👋 Interruption. Au revoir !\n")
    except Exception as e:
        print(f"\n  ❌ Erreur : {e}\n")