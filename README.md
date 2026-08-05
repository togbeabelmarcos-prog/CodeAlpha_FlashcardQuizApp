# 🗂️ CodeAlpha_FlashcardApp

App de cartes mémo (flashcards) en **Python pur** : Tkinter (interface, inclus
nativement dans Python) + SQLite (base de données, inclus nativement).
**Aucune dépendance externe à installer.**

Projet réalisé dans le cadre du stage **CodeAlpha** — Tâche 1 : Application de Quiz Flashcard.

## ✅ Conformité avec la consigne

| Exigence | Statut |
|---|---|
| Question au recto, réponse au verso | ✅ |
| Bouton « Afficher la réponse » | ✅ (+ possibilité de cliquer sur la carte) |
| Navigation « Suivant » / « Précédent » | ✅ |
| Ajouter une flashcard | ✅ |
| Modifier une flashcard | ✅ |
| Supprimer une flashcard | ✅ |
| Interface simple et épurée | ✅ |

Fonctionnalités bonus ajoutées : paquets multiples avec icône/couleur,
mélanger les cartes, filtrer les cartes non maîtrisées, mode sombre,
recherche et tri, statistiques de progression, bilingue FR/EN, 16 paquets
de démonstration, protections contre les entrées malveillantes.

## 🚀 Lancer l'application

Il faut juste Python installé (3.9 ou plus récent).

**Vérifier que Python est installé** (ouvre un terminal / invite de commandes) :
```bash
python --version
```
Si ça ne marche pas, essaie `python3 --version`. Si rien ne marche, installe
Python depuis https://www.python.org/downloads/ (coche bien "Add Python to PATH"
à l'installation sur Windows).

**Lancer l'app :**
```bash
python main.py
```
(ou `python3 main.py` selon ton système)

C'est tout. Pas de `pip install`, pas de Gradle, pas d'émulateur, pas de SDK.

## ✨ Fonctionnalités

- **16 paquets de démo pré-remplis** (vocabulaire, maths, histoire du Bénin,
  biologie, chimie, Python, droit, économie, géographie...) avec plusieurs
  cartes chacun, pour que l'app soit utilisable dès le premier lancement.
  Bien sûr, tu peux ajouter/modifier/supprimer paquets et cartes librement —
  ce contenu n'est là qu'au tout premier démarrage (si ta base est vide).
- Paquets personnalisables avec icône (emoji) et couleur au choix
- Mode révision avec cartes à retourner (clic pour voir la réponse)
- Mélanger les cartes, filtrer les cartes non maîtrisées
- Écran de célébration quand un paquet est entièrement maîtrisé
- Accueil avec recherche, tri (nom / date / progression) et statistiques globales
- Streak de jours d'affilée de révision
- Mode sombre
- Bilingue Français / English, mémorisé automatiquement
- Réglages : thème, langue, réinitialisation des données
- **Interface testée à plusieurs tailles de fenêtre** (de 340px à 500px de
  large) pour garantir qu'aucun bouton ne soit jamais coupé ou invisible

## 🔒 Sécurité des données

- **Anti-injection SQL** : toutes les requêtes utilisent des paramètres liés
  (`?`), jamais de concaténation de texte dans le SQL — la méthode standard
  qui élimine ce risque par construction.
- **Nettoyage des entrées** : les textes saisis (noms, descriptions,
  questions, réponses) sont débarrassés des caractères de contrôle invisibles
  et limités en longueur avant d'être enregistrés.
- **Résistance à la corruption** : si `settings.json` ou la base `.db` sont
  corrompus ou modifiés à la main, l'app les met en quarantaine (`.bak`) et
  repart sur des valeurs saines au lieu de planter.
- Note : il ne s'agit pas d'une app web, donc le "XSS" au sens classique
  (script exécuté par un navigateur) ne s'applique pas ici — il n'y a aucun
  moteur HTML dans le programme. Les protections ci-dessus sont l'équivalent
  pertinent pour une application de bureau.

## 🏗️ Structure

```
main.py                     # Point d'entrée
app/
  db.py                     # Base de données SQLite (paquets, cartes)
  settings.py                # Préférences persistées (JSON) : thème, langue, streak
  theme.py                   # Couleurs clair/sombre, palette des paquets
  strings.py                  # Traductions FR/EN
  widgets.py                  # Composants réutilisables (scroll, boutons)
  app.py                      # Contrôleur principal / navigation entre écrans
  screens/
    language_screen.py        # Choix de la langue (premier lancement)
    home_screen.py             # Accueil : liste des paquets, recherche, stats
    deck_form_screen.py         # Créer / modifier un paquet
    deck_detail_screen.py        # Mode révision
    card_form_screen.py           # Créer / modifier une carte
    settings_screen.py             # Réglages
```

## 💾 Où sont stockées tes données ?

Dans ton dossier utilisateur, sous-dossier `.flashcard_app` :
- **Windows** : `C:\Users\TonNom\.flashcard_app\`
- **Mac/Linux** : `~/.flashcard_app/`

Deux fichiers : `flashcard_app.db` (tes paquets/cartes) et `settings.json`
(tes préférences). Tu peux les sauvegarder/copier pour ne rien perdre.

## 📦 Créer un exécutable (.exe) — optionnel

Si tu veux un `.exe` à double-cliquer sans passer par le terminal :
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name FlashcardApp main.py
```
L'exécutable sera dans le dossier `dist/`.
