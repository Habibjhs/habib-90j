# Habib — Programme 90 Jours (PWA)

Application web progressive (PWA) — programme personnel de bien-être et performance.

## Fichiers
- `index.html` — application complète
- `manifest.json` — configuration PWA
- `sw.js` — service worker (offline + notifications)
- `icon-192.png` / `icon-512.png` — icônes app
- `vercel.json` — config déploiement

## Déploiement sur Vercel (gratuit)

### Étape 1 — Créer un compte Vercel
Aller sur https://vercel.com et créer un compte (gratuit).

### Étape 2 — Déployer via l'interface web
1. Sur vercel.com, cliquer "Add New Project"
2. Choisir "Upload" (pas besoin de GitHub)
3. Glisser-déposer le dossier entier
4. Cliquer "Deploy"
5. Ton URL sera : https://habib-90j.vercel.app (ou similaire)

### Étape 3 — Ajouter à l'écran d'accueil Android
1. Ouvrir l'URL dans Chrome Android
2. Menu (3 points) → "Ajouter à l'écran d'accueil"
3. Confirmer → l'app apparaît comme une vraie appli

## Fonctionnalités
- Accueil : citation du jour, jour du programme, score, 5 piliers
- Suivi : 10 actions quotidiennes à cocher, vue semaine
- Diagnostic : 10 dimensions notées sur 10
- Bilan du soir : accomplissements + 3 priorités du lendemain
- Données sauvegardées localement (localStorage)
- Fonctionne hors connexion
