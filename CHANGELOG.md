# Changelog

Toutes les modifications notables apportées à ce projet sont documentées dans ce fichier.

Format utilisé : SemVer (ex. `vMAJOR.MINOR.PATCH`) et entrées triées de la plus récente à la plus ancienne.

## [Unreleased]
- Aucune modification non publiée pour le moment.

## v0.1.0 — 2025-12-24
- Initial : ajout des fichiers du projet.
  - Commit : "Add files via upload"
  - Auteur : ndombe elie
  - Description : import initial des fichiers du dépôt (structure et contenus initiaux).

---

### Comment rédiger les prochaines entrées
- Utiliser des messages de commit clairs : type(scope): courte description
  - Exemples : `fix(download): corrige gestion des interruptions`, `feat(ui): ajout de l'interface de sélection de qualité`
- Regrouper les changements par catégories :
  - Added — nouvelles fonctionnalités
  - Changed — modifications importantes
  - Fixed — corrections de bugs
  - Deprecated — fonctionnalité obsolète
  - Removed — suppression de fonctionnalité
  - Security — correctifs de sécurité
- À chaque version publier :
  - numéro de version, date (YYYY-MM-DD), liste des changements
  - si nécessaire, notes de migration ou instructions d'installation

### Suggestions pour la suite
- Choisir un schéma de versionnage (SemVer recommandé).
- Ajouter un fichier `CHANGELOG.md` (ce fichier) à la racine du dépôt.
- Lors de chaque PR, ajouter une ligne de changelog correspondant aux modifications.
- Optionnel : automatiser la génération du changelog (ex. conventional commits + semantic-release) si plusieurs contributeurs.

### Contact / Contributeurs
- Auteur initial : ndombe elie
- Pour contribuer : ouvrir une Pull Request en décrivant clairement les changements et la catégorie (Added/Changed/Fixed/etc.).
