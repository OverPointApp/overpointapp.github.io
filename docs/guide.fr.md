# Guide d’utilisation d’OverPoint

[English](guide.md) · [한국어](guide.ko.md) · [日本語](guide.ja.md) · [简体中文](guide.zh-Hans.md) · **Français** · [Deutsch](guide.de.md) · [Format OPHTML](ophtml.fr.md) · [Problèmes et suggestions](https://overpoint.app/fr/support/)

Découvrez comment créer des présentations avec l’IA, peaufiner vos diapositives à la main et les présenter avec la Vue Présentateur sur votre Mac.

![La Vue Présentateur avec la diapositive en cours à gauche, l’aperçu Suivante et les notes à droite, et le minuteur en bas](presenter-en.png)

## 1. Installer et mettre à jour

OverPoint nécessite un **Mac avec puce Apple** (M1 ou ultérieure) sous **macOS 13 Ventura ou ultérieur**.

### Installer depuis le fichier DMG

1. Téléchargez l’image disque DMG sur [overpoint.app](https://overpoint.app/fr/). Les sommes de contrôle SHA-256 permettant de vérifier l’intégrité du fichier figurent dans les [notes de version](../releases).
2. Ouvrez le fichier DMG et faites glisser **OverPoint** dans le dossier **Applications**.
3. Éjectez l’image disque, puis lancez **OverPoint** depuis **Applications**. Les versions officielles sont signées avec un identifiant Developer ID et notariées par Apple.

Si macOS signale que l’application est endommagée, ne l’ouvrez pas — suivez [les consignes d’Apple pour ouvrir des apps en toute sécurité](https://support.apple.com/fr-fr/102445).

### Mettre à jour OverPoint

Les mises à jour automatiques sont activées par défaut. OverPoint recherche périodiquement de nouvelles versions en arrière-plan et installe les mises à jour téléchargées lorsque vous quittez l’application (la vérification et l’installation attendent la fin du diaporama si une présentation est en cours).

- **Vérifier manuellement** — Choisissez **OverPoint → Rechercher des mises à jour…** dans la barre des menus.
- **Modifier la fréquence** — Ouvrez **OverPoint → Réglages…** (⌘,) pour vérifier toutes les heures, toutes les 6 heures, tous les jours ou chaque semaine, ou pour activer et désactiver **Mettre à jour OverPoint automatiquement**.
- Conservez `OverPoint.app` dans `/Applications` ou `~/Applications` avec des droits d’écriture afin que l’installation automatique à la fermeture fonctionne sans accroc.

## 2. Ouvrir, enregistrer et partager des fichiers

### Fichiers `.ophtml` et `.html`

Le format de fichier par défaut d’OverPoint est **`.ophtml`**, qui contient du HTML standard encodé en UTF-8.

- **Créer et ouvrir** — Au lancement, OverPoint ouvre une diapositive de titre vierge prête à être modifiée. Appuyez sur **⌘O** (**Fichier → Ouvrir…**) ou déposez un fichier sur la fenêtre pour ouvrir une présentation `.ophtml`, `.html` ou `.htm`, ou double-cliquez sur n’importe quel fichier `.ophtml` dans le Finder.
- **Importer un fichier PowerPoint ou PDF** — Choisissez **Fichier → Importer…** (**⇧⌘I**) pour convertir un fichier existant en une nouvelle présentation OverPoint avec l’IA. Les présentations PowerPoint (`.pptx` et `.ppt`) sont converties diapositive par diapositive en conservant leur structure, le texte, les tableaux, les images et les notes du présentateur ; les fichiers PDF s’ouvrent d’abord dans la discussion afin que vous puissiez préciser le type de diapositives souhaité.
- **Ouvrir une adresse web** — Appuyez sur **⇧⌘O** (**Fichier → Ouvrir l’adresse…**) pour charger une présentation en ligne à partir d’une URL (mode présentation uniquement).
- **Partager pour un navigateur** — Pour partager une copie que tout le monde peut ouvrir directement dans un navigateur web, choisissez **Fichier → Exporter en HTML sans les notes…** : OverPoint crée une copie `.html` sans les notes du présentateur et laisse la présentation ouverte telle quelle. Pour transmettre aussi les notes, choisissez **Enregistrer sous…** (⇧⌘S) et terminez le nom du fichier par `.html`.
- **Exporter en PDF** — **Fichier → Exporter en PDF…** place chaque diapositive sur sa propre page, telle qu’elle apparaît à sa dernière étape. Les notes du présentateur n’y figurent pas, le texte du PDF peut être recherché et copié, et les liens web ou e-mail visibles sur la diapositive restent cliquables.

### Enregistrement, annulation et sauvegardes

- **Enregistrer (⌘S)** — Écrit vos modifications sur le disque. Les modifications non enregistrées affichent **Modifié** dans le titre de la fenêtre, et OverPoint demande confirmation avant de fermer la fenêtre ou de quitter.
- **Annuler (⌘Z) et Rétablir (⇧⌘Z)** — Revenez en arrière ou avancez étape par étape, aussi bien sur vos retouches manuelles que sur les modifications effectuées par l’IA. L’historique est conservé après l’enregistrement jusqu’à la fermeture de la présentation.
- **Sauvegardes automatiques et modifications externes** — Avant le premier enregistrement d’un fichier existant, OverPoint sauvegarde l’original dans `~/Library/Application Support/OverPoint/Backups/` (en conservant les 30 copies les plus récentes). Un fichier modifié hors d’OverPoint est rechargé automatiquement lorsque vous n’avez aucune modification non enregistrée ; sinon, OverPoint demande confirmation avant de le remplacer.
- **Récupérer les modifications non enregistrées** — Si OverPoint se ferme inopinément, vérifiez l’heure indiquée au prochain lancement avant de choisir de récupérer votre travail. Les dernières secondes de travail et le texte en cours de saisie peuvent manquer.
- **Revenir à une sauvegarde** — Choisissez **Fichier → Revenir à une sauvegarde**, puis sélectionnez une version. Le fichier d’origine reste intact jusqu’à l’enregistrement. Appuyez sur `⌘Z` pour annuler la restauration.
- **Fermer ou quitter** — **⌘W** (ou le bouton rouge de fermeture) ferme uniquement la fenêtre du document actif. Appuyez sur **⌘Q** pour quitter OverPoint.

## 3. Modifier les diapositives

Les nouvelles présentations et les fichiers locaux s’ouvrent dans l’éditeur à trois volets : choisissez une diapositive dans la liste à gauche, modifiez la diapositive active et les notes du présentateur au centre, et discutez avec l’IA à droite.

![L’éditeur avec une diapositive de titre, la liste des diapositives, les notes modifiables et la discussion avec l’agent](editor-en.png)

Le ruban supérieur regroupe les outils en quatre sections :

| Groupe | Commandes |
| --- | --- |
| Fichier | Ouvrir (⌘O), Enregistrer (⌘S) |
| Édition | Annuler (⌘Z), Rétablir (⇧⌘Z), Supprimer (retire l’objet sélectionné, ou la diapositive active lorsque rien n’est sélectionné) |
| Insérer | Nouvelle diapositive (⇧⌘N), Texte (⌥⌘T), Image (⌥⌘I), Vidéo, Espace réservé (⌥⌘P), Tableau, Formes |
| Diaporama | Choix de la disposition d’affichage (Vue Présentateur · Vue Diapositives), Présenter (⌘↩) |

### Diapositives, texte, images et notes

- **Réorganiser, ajouter, copier et supprimer des diapositives** — Dans la liste **Diapositives** à gauche, faites glisser une diapositive pour changer son ordre, ou utilisez `⇧`-clic et `⌘`-clic pour sélectionner plusieurs diapositives et les déplacer ou les supprimer ensemble. Faites un clic droit pour insérer une **Nouvelle diapositive** (`⇧⌘N`) ou une **Diapositive vierge**, **Couper**, **Copier**, **Coller** (dans la même présentation ou dans une autre), **Dupliquer** (`⇧⌘D`) ou **Supprimer la diapositive** (au moins une diapositive doit subsister). Lorsqu’aucun objet n’est sélectionné, l’icône de corbeille du ruban supprime aussi la diapositive active.
- **Ignorer des diapositives (⇧⌘H)** — Choisissez **Édition → Ignorer la diapositive**, ou faites un clic droit dans la liste **Diapositives** et choisissez **Ignorer**, pour écarter du diaporama les diapositives sélectionnées sans les supprimer. La liste les signale par la mention **Ignorée**, et les touches fléchées comme l’aperçu **Suivante** les sautent pendant le diaporama. Une diapositive ignorée s’affiche tout de même si vous la choisissez dans la liste des diapositives ou si vous lancez le diaporama à partir d’elle. Choisissez de nouveau **Ignorer la diapositive** pour rétablir les diapositives. Les diapositives ignorées restent dans les fichiers PDF et HTML exportés.
- **Coller depuis d’autres applications (⌘V)** — Collez des cellules depuis Excel, Numbers ou Google Sheets pour insérer un tableau modifiable (double-cliquez sur une cellule pour modifier son texte), collez sous forme d’images, en conservant la transparence, des formes, graphiques, dessins vectoriels, captures d’écran, images copiées dans le Finder ou une page PDF copiée dans Aperçu, ou collez du texte et des listes sous forme de zone de texte. Vous pouvez aussi **Couper** (`⌘X`), **Copier** (`⌘C`) et **Coller** (`⌘V`) les objets placés sur la diapositive.
- **Texte (⌥⌘T)** — Cliquez ou faites glisser sur la diapositive pour placer une zone de texte, saisissez votre texte, puis appuyez sur `Esc` ou cliquez à l’extérieur une fois terminé. Le texte s’adapte proportionnellement à la diapositive lorsque la fenêtre est redimensionnée.
- **Image (⌥⌘I)** — Intègre une image directement dans le fichier afin que votre présentation reste autonome en un seul fichier. Les photos volumineuses sont optimisées automatiquement.
- **Vidéo** — Choisissez **Édition → Ajouter une vidéo…** ou faites glisser un fichier MP4, M4V ou MOV du Finder sur la diapositive. En mode édition, double-cliquez sur la vidéo pour la lire. Les vidéos de 50 Mo ou moins sont intégrées à la présentation. Pour les vidéos plus volumineuses, envoyez les fichiers liés avec la présentation en conservant la structure des dossiers, y compris le dossier `media` le cas échéant. Le PDF affiche la première image de la vidéo.
- **Espace réservé (⌥⌘P)** — Tracez un cadre en pointillés et décrivez la figure ou l’illustration que vous prévoyez d’ajouter. Remplacez-le vous-même plus tard ou demandez à l’IA de le remplir.
- **Tableau** — Cliquez sur **Tableau** dans le ruban pour placer un tableau vide sur la diapositive, puis double-cliquez sur une cellule pour la remplir (`Tab` passe à la cellule suivante). Pour ajouter ou supprimer des rangs et des colonnes, cliquez sur une cellule et choisissez une commande dans **Format → Tableau**. Pour modifier les rangs et les colonnes d’un tableau contenant des cellules fusionnées, demandez à l’IA.
- **Formes, lignes et flèches** — Cliquez sur **Formes** dans le ruban, choisissez ce que vous voulez dessiner et faites glisser le pointeur sur la diapositive, ou cliquez pour insérer la forme à sa taille standard. Maintenez `⇧` pendant le tracé pour obtenir un carré, un cercle ou une ligne orientée par pas de 45°. Double-cliquez sur une forme pour y écrire, et cliquez sur une ligne puis faites glisser l’une de ses extrémités pour déplacer uniquement celle-ci. Modifiez le remplissage, la couleur et l’épaisseur de la ligne ainsi que les pointes de flèche dans la barre de format ou le menu **Format**.
- **Format (barre de format et menu Format)** — Sélectionnez un objet pour afficher la barre de format au-dessus de la diapositive. Changez la taille du texte (`⌘>`, `⌘<`), le gras (`⌘B`), la couleur et l’alignement de toute la zone de texte ou de tout le tableau, mettez l’objet au premier plan ou à l’arrière-plan, ou dupliquez-le (`⌘D`). Le menu **Format** propose les mêmes commandes.
- **Déplacer, redimensionner et modifier** — Faites glisser un objet pour le repositionner (il s’aligne automatiquement sur la diapositive et sur les autres objets ; maintenez la touche `⌘` enfoncée pour le déplacer librement), tirez la poignée inférieure droite pour le redimensionner, double-cliquez pour modifier le texte et appuyez sur `⌫` (Supprimer) ou cliquez sur la corbeille pour le retirer. Le texte qui fait partie de la mise en page de la diapositive, comme un contenu rédigé par l’IA, n’est pas un objet, mais il se modifie aussi sur place : double-cliquez dessus, saisissez votre texte, puis appuyez sur `Return` ou `Esc` ou cliquez à l’extérieur une fois terminé. Appuyez sur `⇧Return` pour aller à la ligne. Si le texte contient des mots en gras, des liens ou des images, double-cliquez exactement sur les lettres à changer : seule la partie comprise entre ces éléments est modifiée. Pour modifier les liens, les boutons, les blocs de code, le texte écrit par un script, ou encore la mise en page et les images du contenu, demandez à l’IA ou éditez le code source HTML.
- **Travailler avec plusieurs objets** — Cliquez sur les objets en maintenant `⇧`, tracez depuis un endroit vide de la diapositive un cadre qui les entoure entièrement, ou cliquez sur un endroit vide de la diapositive et appuyez sur `⌘A` pour tous les sélectionner. Vous pouvez ensuite les déplacer, les mettre en forme, les copier, les dupliquer ou les supprimer ensemble. Choisissez **Format → Aligner les objets** pour aligner leurs bords ou les espacer régulièrement. Le redimensionnement se fait objet par objet.
- **Rechercher et remplacer (⌘F)** — Choisissez **Édition → Rechercher et remplacer…** pour rechercher du texte dans toutes les diapositives et dans les notes du présentateur. Appuyez sur `Return` dans le champ de recherche pour passer au résultat suivant, puis cliquez sur **Remplacer** pour ce résultat ou sur **Tout remplacer** pour tous les résultats. Un seul `⌘Z` annule **Tout remplacer**. La recherche ne porte pas sur le texte des liens, des boutons, des blocs de code et des dessins, ni sur le texte écrit par un script.
- **Notes du présentateur (⌥⌘N)** — Écrivez dans le volet de notes sous la diapositive. Les notes n’apparaissent qu’en Vue Présentateur et restent masquées sur l’écran du public comme dans les navigateurs web.

Si OverPoint ne parvient pas à associer une diapositive générée dynamiquement à son code source HTML, il laisse le fichier intact et en indique la raison — utilisez alors le volet de discussion avec l’IA pour modifier ce type de présentation.

## 4. Créer et modifier avec l’IA

Vous pouvez créer, modifier et présenter vos diapositives sans connecter aucun service d’IA, ou connecter un agent de programmation IA pour rédiger un exposé complet à partir de vos notes et affiner mises en page, schémas et animations en dialoguant avec lui.

### Configurer Claude Code, Codex ou Antigravity

1. Appuyez sur **⌘K** pour activer le volet de discussion, puis choisissez [Claude Code](https://claude.com/claude-code), Codex ou [Antigravity CLI](https://antigravity.google). Un compte auprès du service choisi est requis et ses limites d’utilisation s’appliquent.
2. Si l’outil en ligne de commande n’est pas encore installé, cliquez sur **Installer** et confirmez pour lancer le programme d’installation officiel (ni Node.js ni mot de passe administrateur ne sont nécessaires).
3. Cliquez sur **Se connecter** et terminez l’authentification dans votre navigateur (si un code vous est fourni, collez-le dans la zone de discussion et appuyez sur `Return`). Une fois connecté, choisissez le **modèle** souhaité ainsi que l’**effort de réflexion**.

Si vous installez l’outil ou vous connectez depuis Terminal ou une application externe, cliquez sur le bouton d’actualisation (`↻`) dans le volet de discussion.

### Envoyer des demandes et joindre des fichiers

- **Demandes contextuelles** — OverPoint inclut automatiquement le numéro, le titre et l’étape de la diapositive active ; vous pouvez ainsi demander « Raccourcis le titre de cette diapositive à une ligne » ou « Dévoile ce schéma étape par étape, à chaque clic ». Sélectionnez d’abord un ou plusieurs objets pour les cibler directement (« Double la largeur de cette image »).
- **Fichiers joints de référence** — Cliquez sur le trombone, faites glisser des fichiers dans la discussion ou collez des images et captures d’écran dans le champ de saisie. Vous pouvez joindre **jusqu’à 6 fichiers par demande, jusqu’à 200 Mo chacun**.
- **Changer d’outil d’IA ou repartir de zéro** — Si vous passez à un autre outil d’IA, il reprend votre conversation récente sur la présentation ouverte. Pour commencer sans l’ancienne conversation, cliquez sur le bouton **Nouvelle conversation** (une bulle avec un signe plus) en haut de la discussion. La discussion est effacée, mais votre présentation et le texte non envoyé sont conservés.

| Type de fichier | Ce que reçoit l’IA |
| --- | --- |
| PDF | Texte extrait page par page et images rendues des pages (jusqu’à 80 pages) |
| PowerPoint (`.pptx`, `.ppt`) | Texte des diapositives, positions de mise en page, tableaux, notes du présentateur et images intégrées |
| Word · RTF · ODT | Texte extrait du document |
| Images et fichiers texte | Contenu d’origine (les images HEIC, TIFF et BMP sont automatiquement converties en PNG) |

Exportez vos fichiers Keynote, Pages et Numbers au format PDF ou `.pptx` avant de les joindre.

> **Vérification de confidentialité avant l’envoi :** L’envoi d’une demande transmet au fournisseur d’IA sélectionné une copie de la présentation en cours (modifications non enregistrées comprises) ainsi que les fichiers joints. Joignez toute feuille CSS externe dont l’agent a besoin et toute image qu’il doit voir, même si elle figure déjà sur une diapositive, et assurez-vous qu’aucune donnée sensible n’y figure avant l’envoi. Si vous changez d’outil d’IA puis envoyez une demande, le nouveau fournisseur reçoit aussi votre conversation récente sur la présentation et les fichiers que vous y avez joints.

### Aperçu en direct et application des modifications

- **Aperçu en direct** — Pendant que l’IA crée ou modifie des diapositives, les diapositives mises à jour apparaissent en direct dans l’éditeur et dans la liste des diapositives. L’aperçu ne modifie pas encore votre document ouvert : si vous enregistrez ou lancez un diaporama en cours de traitement, c’est votre version d’avant la demande qui est utilisée.
- **Appliquer ou annuler** — Une fois la demande terminée, OverPoint applique la mise à jour en une seule étape — appuyez sur **⌘Z** à tout moment pour l’annuler. Si vous interrompez une demande longue avant la fin, cliquez sur **Appliquer cette partie** pour conserver les diapositives déjà produites.

## 5. Présenter un diaporama

1. Connectez un écran externe ou un projecteur si vous en utilisez un, puis choisissez **Vue Présentateur** ou **Vue Diapositives** dans le ruban.
2. Cliquez sur **Présenter** ou appuyez sur **⌘↩**. Le minuteur démarre et OverPoint empêche automatiquement la mise en veille des écrans et l’économiseur d’écran.
3. Avancez avec les touches fléchées, la barre d’espace (`Space`) ou une télécommande sans fil. L’aperçu **Suivante** montre ce qu’un appui sur la flèche droite (`→`) dévoilera à l’étape suivante, y compris les étapes intermédiaires sur la diapositive active.
4. Tout survol de graphique, glissement de curseur ou clic de bouton sur votre diapositive active est répercuté en temps réel sur l’écran du public, tandis que la vidéo et le son ne sont diffusés que sur l’écran du public.
5. Appuyez de nouveau sur **⌘↩** — ou sur **Esc** lorsque le pointeur laser et le stylo sont désactivés — pour arrêter le diaporama et revenir à l’éditeur.

### Dispositions d’affichage

Changez de disposition à tout moment depuis le ruban, le menu **Diaporama** ou la barre inférieure pendant la présentation :

| Disposition | Votre écran | Écran externe |
| --- | --- | --- |
| Vue Présentateur | Diapositive active, aperçu Suivante, notes du présentateur et minuteur | Diapositives en plein écran |
| Vue Diapositives | Diapositives en plein écran | Diapositives en plein écran |

- **Écran unique et visioconférence** — Sur un seul écran, choisissez **Vue Diapositives** lorsque vous partagez votre écran lors d’un appel vidéo afin que les participants ne voient que les diapositives.
- **Masquer l’écran et permuter les écrans** — Appuyez sur **⌘B** pour masquer temporairement l’écran du public, et sur **⌥⌘S** pour permuter l’écran du présentateur et celui du public. La Vue Présentateur désactive temporairement la recopie vidéo de macOS pendant l’exposé, puis la rétablit ensuite.
- **Conseil pour les écrans 4K** — Sur un moniteur externe ou un projecteur 4K, le réglage de mise à l’échelle macOS « Similaire à 1920 × 1080 » (HiDPI) garantit un rendu fluide sur les deux écrans.

### Pointeur laser et annotations

![La Vue Présentateur avec les outils de dessin ouverts, un trait souligné en rouge et un surlignage jaune](ink-en.png)

Soulignez des éléments en direct sur votre écran et sur celui du public sans modifier le fichier de présentation :

- **Pointeur laser (⌘L)** — Transforme le curseur en point laser rouge doté d’une brève traînée tout en laissant la possibilité de cliquer normalement sur les commandes interactives de la diapositive.
- **Stylo et surligneur (⌘P)** — Annotez avec le **Stylo**, le **Surligneur** ou la **Gomme** (effacement trait par trait) en choisissant la **Couleur du stylo** parmi huit teintes, ou cliquez sur la corbeille pour effacer toutes les annotations de la diapositive active. Vos tracés restent attachés à chaque diapositive lorsque vous naviguez dans la présentation et s’effacent automatiquement à la fin du diaporama.
- Tant que le mode dessin est actif, faire glisser la souris trace de l’encre au lieu de cliquer sur les éléments de la diapositive ; utilisez le clavier pour avancer, et appuyez sur **⌘P** ou **Esc** pour poser le stylo.

### Minuteur et réglages d’apparence

![L’éditeur en mode sombre avec la liste des diapositives, les notes et la discussion avec l’agent](editor-dark-en.png)

- **Durée cible de l’exposé** — Définissez une durée dans **Diaporama → Durée de la présentation** (mémorisée par présentation). Le minuteur passe au jaune lorsqu’il reste 3 minutes, puis au rouge lorsque le temps est dépassé.
- **Apparence (⌘,)** — Dans **OverPoint → Réglages…** (ou via le menu **Affichage → Apparence**), choisissez **Selon le système**, **Clair** ou **Sombre**, et réglez la taille du texte de la discussion (11–20 pt). L’option **Vue Présentateur sombre pendant la présentation** (activée par défaut) assombrit l’interface du présentateur dans une salle peu éclairée sans altérer les couleurs de vos diapositives.
- **Langue** — Suit automatiquement la langue système de macOS parmi le français, l’anglais, le coréen, le japonais, le chinois simplifié et l’allemand.

## 6. Raccourcis clavier et exemples de présentations

### Raccourcis clavier

Lorsque la diapositive a le focus, les touches ordinaires (flèches, `Space`, etc.) sont transmises à la présentation, tandis qu’OverPoint utilise des raccourcis avec `⌘` ainsi que `Esc` pendant le diaporama.

#### Commandes de diaporama

| Raccourci | Action |
| --- | --- |
| ⌘↩ | Lancer ou arrêter le diaporama |
| Esc | Désactiver le pointeur laser ou poser le stylo (ou arrêter le diaporama lorsqu’aucun n’est actif) |
| ⌘L | Activer ou désactiver le pointeur laser |
| ⌘P | Activer ou désactiver le dessin au stylo et au surligneur |
| ⌘B | Masquer ou réafficher l’écran du public |
| ⌘G | Aller directement à une diapositive depuis la liste des diapositives |
| ⌘T / ⇧⌘T | Démarrer ou suspendre le minuteur / le réinitialiser |
| ⌘+ / ⌘− | Agrandir / réduire le texte des notes du présentateur |
| ⌥⌘S | Permuter l’écran du présentateur et celui du public |

#### Fichiers et édition

| Raccourci | Action |
| --- | --- |
| ⌘N / ⌘O / ⇧⌘O | Nouvelle présentation / ouvrir un fichier / ouvrir une adresse web |
| ⇧⌘I | Importer un fichier PowerPoint (`.ppt`, `.pptx`) ou PDF |
| ⌘S / ⇧⌘S | Enregistrer / Enregistrer sous… |
| ⌘Z / ⇧⌘Z | Annuler / Rétablir (couvre les retouches manuelles et les modifications de l’IA) |
| ⌘X / ⌘C / ⌘V | Couper / Copier / Coller des objets, diapositives, tableaux, graphiques ou du texte |
| ⌘A | Sélectionner tous les objets de la diapositive |
| ⌘F | Rechercher et remplacer du texte dans les diapositives et les notes du présentateur |
| ⇧⌘N / ⇧⌘D / ⇧⌘H | Insérer une nouvelle diapositive / dupliquer la diapositive sélectionnée / ignorer les diapositives sélectionnées |
| ⌥⌘T / ⌥⌘I / ⌥⌘P | Insérer une zone de texte / une image / un espace réservé |
| ⌘> / ⌘< / ⌘B | Agrandir / réduire / mettre en gras le texte de l’objet sélectionné |
| ⌘{ / ⌘\| / ⌘} | Aligner le texte à gauche / au centre / à droite |
| ⇧⌘F / ⇧⌘B / ⌘D | Mettre l’objet sélectionné au premier plan / le mettre à l’arrière-plan / le dupliquer |
| ⌥⌘N / ⌘K | Placer le curseur dans les notes du présentateur / le volet de discussion IA |
| ⌘R | Recharger la présentation à la diapositive active |
| ⌘, | Ouvrir Réglages… |
| ⌘W / ⌘Q | Fermer la fenêtre du document / quitter OverPoint |

### Exemples de présentations et création OPHTML

Chaque exemple ci-dessous est un fichier HTML autonome que vous pouvez essayer directement dans votre navigateur ou télécharger pour l’ouvrir dans OverPoint :

| Exemple | Fichier |
| --- | --- |
| Présentation de départ avec notes du présentateur et deux étapes d’affichage (en anglais) | [starter.html](../examples/starter.html) |
| Graphique interactif, curseur et bouton (en anglais) | [demo.html](../examples/demo.html) |
| Moteur de diapositives personnalisé utilisant `window.OverPointDeck` (en anglais) | [api.html](../examples/api.html) |
| Présentation découverte d’OverPoint en 12 diapositives avec 3D en temps réel et simulation en direct (en français) | **[Sample.fr.html](../examples/Sample.fr.html)** |

La présentation découverte est également disponible en [English](../examples/Sample.en.html) · [한국어](../examples/Sample.html) · [日本語](../examples/Sample.ja.html) · [简体中文](../examples/Sample.zh-Hans.html) · [Deutsch](../examples/Sample.de.html).

Pour rédiger directement des diapositives en HTML, CSS et JavaScript, intégrer un moteur de diapositives personnalisé (`window.OverPointDeck`) ou générer des fichiers `.ophtml` avec des outils d’IA externes, consultez la spécification du **[Format OPHTML](ophtml.fr.md)**.
