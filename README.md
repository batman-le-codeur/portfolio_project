# 📊 Système de Gestion de Portefeuille d'Investissement

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![POO](https://img.shields.io/badge/POO-Héritage%20%7C%20Polymorphisme%20%7C%20Encapsulation-green.svg)](https://)
[![License](https://img.shields.io/badge/Licence-Éducatif-orange.svg)]()

## 📋 Description

Ce projet est une application de **gestion de portefeuille d'investissement** développée en Python dans le cadre d'un TP sur la Programmation Orientée Objet (POO).

L'application permet de :
- 📈 Gérer différents types d'actifs financiers (Actions, Obligations, Cryptomonnaies)
- 💰 Calculer la valeur totale d'un portefeuille
- 📊 Simuler des rendements et des variations de marché
- 📄 Générer des rapports d'investissement détaillés
- 💾 Sauvegarder et charger des portefeuilles au format JSON

## 🎯 Objectifs Pédagogiques

Ce projet met en œuvre les concepts fondamentaux de la POO :

| Concept | Implémentation |
|---------|----------------|
| **Encapsulation** | Attributs privés (`_attribut`), propriétés avec validation |
| **Héritage** | Classe abstraite `Actif` héritée par `Action`, `Obligation`, `Crypto` |
| **Polymorphisme** | Méthode `calculer_rendement()` aux comportements différents |
| **Abstraction** | Classe `Actif(ABC)` avec méthode abstraite |

## 🏗️ Architecture du Projet

```
portfolio_project/
│
├── actif.py              # Classe abstraite Actif (ABC)
├── action.py             # Classe Action (actions boursières)
├── obligation.py         # Classe Obligation (obligations)
├── crypto.py             # Classe Crypto (cryptomonnaies)
├── portefeuille.py       # Classe Portefeuille (gestion des actifs)
├── main.py               # Interface CLI et point d'entrée
├── portefeuille.json     # Fichier de sauvegarde (créé automatiquement)
└── README.md             # Ce fichier
```

## 📊 Diagramme UML

```
┌────────────────────────────┐
│         <<abstract>>       │
│           Actif            │
├────────────────────────────┤
│ - _nom: str                │
│ - _valeur: float           │
├────────────────────────────┤
│ + __init__(nom, valeur)    │
│ + nom: property            │
│ + valeur: property         │
│ + {abstract} rendement()   │
└────────────────────────────┘
              △
     ┌────────┼────────┐
     │        │        │
┌────┴────┐ ┌─┴────┐ ┌─┴─────┐
│ Action  │ │Oblig.│ │ Crypto│
├─────────┤ ├──────┤ ├───────┤
│_prix_achat││_val_nom││_prix_achat│
│_prix_actuel││_taux  ││_prix_actuel│
│_dividende ││_duree ││_quantite│
│_quantite  ││_quantite││       │
└─────────┘ └──────┘ └───────┘

┌────────────────────────────┐
│       Portefeuille         │
├────────────────────────────┤
│ - _nom: str                │
│ - _actifs: List[Actif]     │
├────────────────────────────┤
│ + ajouter_actif()          │
│ + supprimer_actif()        │
│ + valeur_totale()          │
│ + rendement_global()       │
│ + simuler_variation()      │
│ + afficher_resume()        │
│ + sauvegarder_json()       │
└────────────────────────────┘
```

## 🚀 Installation et Exécution

### Prérequis

- Python 3.8 ou supérieur
- Aucune bibliothèque externe requise (uniquement la bibliothèque standard)

### Installation

```bash
# 1. Cloner ou télécharger le projet
git clone https://github.com/votre-repo/portfolio-project.git
cd portfolio-project

# 2. (Optionnel) Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
```

### Exécution

```bash
python main.py
```

## 🎮 Utilisation

### Menu Principal

```
╔══════════════════════════════════════════════════════════════════════╗
║      📊 SYSTÈME DE GESTION DE PORTEFEUILLE D'INVESTISSEMENT         ║
╚══════════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────┐
│                     MENU PRINCIPAL                       │
├──────────────────────────────────────────────────────────┤
│    1. 🆕  Créer un nouveau portefeuille                  │
│    2. ➕  Ajouter un actif                               │
│    3. ➖  Supprimer un actif                             │
│    4. 📊  Afficher le rapport complet                    │
│    5. 📈  Simuler une variation de marché                │
│    6. 💾  Sauvegarder le portefeuille (JSON)             │
│    7. 📂  Charger un portefeuille (JSON)                 │
│    8. 🚀  Lancer la démo automatique                     │
│    9. 📝  Analyse POO                                    │
│    0. 🚪  Quitter                                        │
└──────────────────────────────────────────────────────────┘
```

### Types d'Actifs Supportés

| Type | Caractéristiques | Calcul du rendement |
|------|-----------------|---------------------|
| **Action** | Prix achat, prix actuel, dividende, quantité | `(Δprix × Qté) + (dividende × Qté)` |
| **Obligation** | Valeur nominale, taux, durée, quantité | `Nominale × Taux × Durée × Qté` |
| **Crypto** | Prix achat, prix actuel, quantité | `Δprix × Qté` |

### Exemple de Session

```bash
# Création du portefeuille
👉 Votre choix : 1
Nom du portefeuille : Mon Épargne
✅ Portefeuille 'Mon Épargne' créé !

# Ajout d'une action
👉 Votre choix : 2
Type d'actif : 1 (Action)
Symbole : AAPL
Prix d'achat : 150
Prix actuel : 175
Dividende : 0.92
Quantité : 10
✅ AAPL ajouté au portefeuille.

# Affichage du rapport
👉 Votre choix : 4

======================================================================
  📊 RAPPORT DU PORTEFEUILLE : Mon Épargne
======================================================================
  📌 Nombre d'actifs : 1
  💰 Valeur totale investie : 1,500.00 €
  📈 Valeur actuelle : 1,750.00 €
  🎯 RENDEMENT GLOBAL : +16.67%
======================================================================
```

## 📁 Format de Sauvegarde JSON

Les portefeuilles sont sauvegardés au format JSON. Exemple :

```json
{
  "nom": "Mon Portefeuille",
  "date_sauvegarde": "2024-01-15T14:30:00",
  "version": "1.0",
  "actifs": [
    {
      "type": "Action",
      "nom": "AAPL",
      "prix_achat": 150.0,
      "prix_actuel": 175.0,
      "dividende": 0.92,
      "quantite": 10
    }
  ]
}
```

## 🔍 Analyse POO - Questions du TP

### 1. Pourquoi utiliser une classe abstraite ?

La classe abstraite `Actif` définit un **contrat** que toutes les classes filles doivent respecter. Elle garantit que chaque type d'actif implémente obligatoirement la méthode `calculer_rendement()`. 

```python
class Actif(ABC):
    @abstractmethod
    def calculer_rendement(self) -> float:
        pass  # Les classes filles DOIVENT implémenter cette méthode
```

**Avantages :**
- Évite les oublis d'implémentation
- Permet au portefeuille de manipuler des `Actif` sans connaître leur type précis
- Respect du principe "Programmer vers une interface, pas une implémentation"

### 2. Où observe-t-on le polymorphisme ?

Le polymorphisme s'observe dans la méthode `calculer_rendement_global()` de la classe `Portefeuille` :

```python
def calculer_rendement_global(self) -> float:
    for actif in self.__actifs:
        rendement = actif.calculer_rendement()  # ← Polymorphisme !
        # Le comportement change selon le type réel (Action, Obligation, Crypto)
```

### 3. En quoi l'encapsulation protège les données ?

L'encapsulation est assurée par :
- Les attributs préfixés par `_` (protégés)
- Les propriétés (`@property`) et setters avec validation

```python
@valeur.setter
def valeur(self, nouvelle_valeur: float):
    if nouvelle_valeur < 0:
        raise ValueError("La valeur ne peut pas être négative.")
    self.__valeur = nouvelle_valeur
```

### 4. Comment rendre le système extensible ?

Pour ajouter un nouveau type d'actif (ex: ETF) :

```python
class ETF(Actif):
    def __init__(self, nom, prix_achat, prix_actuel, frais_gestion, quantite):
        super().__init__(nom, prix_actuel)
        self._prix_achat = prix_achat
        self._frais_gestion = frais_gestion
        self._quantite = quantite
    
    def calculer_rendement(self) -> float:
        # Logique spécifique aux ETF
        gain = (self._valeur - self._prix_achat) * self._quantite
        frais = self._frais_gestion * self._quantite
        return ((gain - frais) / (self._prix_achat * self._quantite)) * 100
```

**Aucune modification des classes existantes n'est nécessaire !**

## 🧪 Tests et Démo

### Lancer la démo automatique

```bash
# Dans le menu principal, choisissez l'option 8
👉 Votre choix : 8
```

La démo crée automatiquement un portefeuille avec :
- 3 Actions (AAPL, MSFT, TOTAL)
- 2 Obligations (OAT 2030, Corporate 2028)
- 2 Cryptos (BTC, ETH)

### Simulation de marché

```bash
# Option 5 dans le menu principal
👉 Votre choix : 5

Scénarios disponibles :
  1. Marché haussier (+5%)
  2. Correction (-3%)
  3. Krach (-10%)
  4. Bull run (+15%)
  5. Personnalisé
```

## 📈 Formules de Calcul

### Action
```
Rendement (%) = [(Prix actuel - Prix achat) × Qté + (Dividende × Qté)] / (Prix achat × Qté) × 100
```

### Obligation
```
Rendement (%) = (Valeur nominale × Taux × Durée × Qté) / (Valeur nominale × Qté) × 100
```

### Crypto
```
Rendement (%) = (Prix actuel - Prix achat) × Qté / (Prix achat × Qté) × 100
```

### Rendement Global du Portefeuille
```
Rendement global (%) = Somme( Rendement_actif × Poids_actif )
où Poids_actif = Valeur_actuelle_actif / Valeur_totale_portefeuille
```

## 🔧 Bonus Implémentés

| Bonus | Statut | Description |
|-------|--------|-------------|
| Sauvegarde JSON | ✅ | Export/Import au format JSON |
| Gestion des exceptions | ✅ | Try/Except avec messages clairs |
| Logging | ✅ | Journalisation des actions |
| Interface CLI | ✅ | Menu interactif coloré |
| Demo automatique | ✅ | Portefeuille pré-rempli |

## 🐛 Dépannage

### Erreur : "La valeur ne peut pas être négative"
**Cause :** Tentative d'ajout d'un prix ou d'une quantité négative  
**Solution :** Entrez des valeurs positives

### Erreur : "TypeError: Can't instantiate abstract class"
**Cause :** Tentative de création directe d'un objet `Actif`  
**Solution :** Utilisez les classes filles (`Action`, `Obligation`, `Crypto`)

### Fichier JSON non trouvé au chargement
**Cause :** Aucune sauvegarde n'existe encore  
**Solution :** Sauvegardez d'abord votre portefeuille (option 6)

## 📚 Prérequis Techniques

- Python 3.8+
- Concepts POO maîtrisés
- Aucune dépendance externe

## 👨‍💻 Auteur

Projet réalisé dans le cadre du **TP 2 : Système de Gestion de Portefeuille d'Investissement**

## 📄 Licence

Ce projet est à usage éducatif uniquement.

---

## 🙏 Remerciements

- Aux enseignants pour l'encadrement
- À la communauté Python pour les ressources

---

**✨ Bonne gestion de vos investissements ! ✨**
```

## Instructions pour utiliser ce README

1. **Créez un fichier** nommé `README.md` dans le dossier de votre projet
2. **Copiez-collez** l'intégralité du contenu ci-dessus
3. **Personnalisez** éventuellement :
   - Le nom d'utilisateur GitHub dans le lien de clonage
   - La date dans l'exemple JSON
   - Ajoutez des captures d'écran si vous en avez

## Aperçu du rendu dans GitHub

Une fois le fichier créé, sur GitHub il apparaîtra comme suit :

- ✅ Les titres sont hiérarchisés (`#`, `##`, `###`)
- ✅ Les tableaux sont correctement formatés
- ✅ Les blocs de code sont colorés selon le langage
- ✅ Les badges s'affichent en haut
- ✅ Les émojis sont visibles

## Conseils supplémentaires pour votre rapport

Si vous devez rendre un **rapport PDF** à part (demandé dans le sujet), vous pouvez :

1. Convertir ce README en PDF avec un outil comme `pandoc`
2. Ou copier le contenu dans votre traitement de texte
3. Ajouter des captures d'écran de l'exécution
4. Ajouter le diagramme UML (vous pouvez le créer avec draw.io ou Lucidchart)
