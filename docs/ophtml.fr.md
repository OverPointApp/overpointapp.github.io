# Format OPHTML

[English](ophtml.md) · [한국어](ophtml.ko.md) · [日本語](ophtml.ja.md) · [简体中文](ophtml.zh-Hans.md) · **Français** · [Deutsch](ophtml.de.md) · [Guide](guide.fr.md)

**Brouillon 1.0** · [Présentation de départ](../examples/starter.html) · [Exemple interactif](../examples/demo.html) · [Exemple d’API JavaScript](../examples/api.html)

**OPHTML** est le format de présentation HTML d’OverPoint : chaque présentation tient en un seul fichier HTML encodé en UTF-8 (`.ophtml`) qui s’ouvre dans OverPoint sur macOS et s’exécute directement dans n’importe quel navigateur web lorsqu’il est enregistré ou copié en `.html`.

Le HTML, le CSS et le JavaScript standards contenus dans le document gèrent la mise en page, les animations, la 3D, la vidéo, l’audio, la navigation et les apparitions par étapes. Le format OPHTML définit les conventions minimales sur lesquelles s’appuient OverPoint et les outils d’IA pour repérer les diapositives, les étapes, les notes du présentateur et les objets de l’éditeur — et pour réécrire les modifications dans le fichier source en toute sécurité.

- **Démarrage rapide** — Copiez [`starter.html`](../examples/starter.html), puis dupliquez ou réordonnez des éléments `<section>` entiers à l’intérieur de `<main>`. Son code complet figure aussi à la [section 9](#9-code-complet-de-la-présentation-de-départ). Son script maintient automatiquement les numéros de page et le nombre total de diapositives à jour. Vous pouvez aussi choisir **Fichier → Nouveau** dans OverPoint pour créer une présentation OPHTML 1.0 vierge.
- **Niveaux de règles** — Les règles **Obligatoire** définissent une nouvelle présentation OPHTML modifiable. Les pratiques **Recommandé** rendent la navigation, l’édition manuelle et les retouches par l’IA plus fiables. Les attributs **Facultatif** ajoutent des métadonnées utiles au besoin.
- **Compatibilité et évolution** — OverPoint ouvre également les [présentations HTML existantes](#7-compatibilité-avec-les-présentations-existantes) au mieux de ses possibilités et n’impose pas toutes les règles au chargement d’un fichier. Respectez les règles d’extension de la [section 5](#5-extensibilité-et-gestion-des-versions) afin que les présentations créées aujourd’hui restent valides dans les versions ultérieures.

## 1. Structure du fichier et du document

### Fichier et métadonnées

| Niveau | Élément | Règle |
| --- | --- | --- |
| Obligatoire | Fichier | Enregistrez le document en HTML encodé en UTF-8. Les nouvelles présentations utilisent par défaut l’extension `.ophtml`, qui s’ouvre dans OverPoint d’un double-clic dans le Finder. OverPoint ouvre aussi les fichiers `.html`, `.htm` et `.xhtml`. Enregistrez ou partagez une copie `.html` pour une consultation directe dans un navigateur. |
| Obligatoire | En-tête du document | Incluez `<meta charset="utf-8">` ainsi qu’une balise `<title>` descriptive à l’intérieur de `<head>`. |
| Recommandé | Fichier unique | Gardez le CSS et le JavaScript intégrés dans le même fichier HTML afin que la présentation fonctionne de manière autonome dans un navigateur et s’édite proprement avec l’éditeur IA intégré (qui travaille sur une copie unique du fichier HTML). |
| Recommandé | Images et médias | Intégrez les images sous forme d’URL `data:`, réduites à environ 2 000 pixels sur le grand côté. Conservez les longues vidéos et les longs enregistrements audio dans des fichiers séparés, dans le dossier de la présentation ou l’un de ses sous-dossiers (OverPoint ne peut pas lire les fichiers situés ailleurs), faites-y référence par un chemin relatif tel que `media/intro.mp4` et déplacez-les avec la présentation. |
| Recommandé | Version du format | Déclarez la version OPHTML visée sur `<html>`, par exemple `<html lang="fr" data-overpoint-version="1.0">`. Voir [Règles de version](#règles-de-version). |

### Structure des diapositives

| Niveau | Élément | Règle |
| --- | --- | --- |
| Obligatoire | Éléments de diapositive | Écrivez directement dans le code source un élément `<section class="slide">…</section>` par diapositive, dans l’ordre de présentation. Incluez au moins une diapositive et n’imbriquez jamais de diapositives les unes dans les autres. |
| Obligatoire | Diapositive active | Exactement une diapositive doit porter la classe `is-active` après l’initialisation et après chaque déplacement. Utilisez le CSS pour que seule cette diapositive soit visible et interactive. |
| Obligatoire | Titre de diapositive | Donnez à chaque diapositive un titre (`h1`, `h2` ou `h3`) ou définissez `data-title`. Utilisez `data-title` lorsque la liste des diapositives doit afficher un intitulé plus court. |
| Recommandé | Conteneur | Placez toutes les diapositives comme enfants directs d’un unique élément `<main>`. |
| Recommandé | Identifiant (`id`) | Attribuez à chaque diapositive un `id` commençant par une lettre et unique dans tout le document, et conservez-le lorsque vous réordonnez ou renommez des diapositives. Les liens internes (`<a href="#time-plan">`) et les modifications du code source s’appuient sur `id` pour rester rattachés à la bonne diapositive. |
| Facultatif | Nom de section | Définissez `data-section="Ordre du jour"` sur chaque diapositive devant afficher un libellé de section à côté de son titre dans la liste des diapositives. |
| Facultatif | Diapositive ignorée | Ajoutez `data-overpoint-skip` à une diapositive pour l’écarter du diaporama. Pendant le diaporama, OverPoint la saute dans les deux sens et ne l’affiche que si elle est choisie dans la liste des diapositives ou si le diaporama est lancé à partir d’elle. Elle reste comprise dans le nombre de diapositives, dans les fichiers exportés et dans l’affichage du navigateur. |

Une présentation dotée d’un [moteur de diapositives personnalisé](#6-api-de-moteur-de-diapositives-personnalisé) peut dessiner ses diapositives sans ces éléments. `window.OverPointDeck` fournit alors le nombre de diapositives, la position, les étapes, les titres et les notes à la place des éléments et attributs des sections 1 à 3, et les touches fléchées suivent toujours la section 2. OverPoint présente normalement une telle présentation, mais ses diapositives ne peuvent pas être modifiées à la main.

La diapositive suivante affiche « Comment utiliser nos 20 minutes ? » à l’écran et apparaît dans la liste des diapositives sous le titre « Répartition du temps », dans la section « Ordre du jour ». Consultez la [section 9](#9-code-complet-de-la-présentation-de-départ) pour voir la feuille de style CSS et le script de navigation complets.

```html
<section class="slide" id="time-plan" data-section="Ordre du jour" data-title="Répartition du temps"
         data-steps="2" data-step="0">
  <h2>Comment utiliser nos 20 minutes ?</h2>
  <p data-at="1" hidden>5 premières min — Formuler la question en une phrase.</p>
  <p data-at="2" hidden>15 min suivantes — Comparer les options, désigner un responsable et fixer une échéance.</p>
  <aside class="notes" hidden>
    <p>Demander à l’équipe comment elle répartirait le temps.<br>Attendre une réponse avant d’afficher la première étape.</p>
    <p>À la deuxième étape, demander à quelqu’un de porter la décision.</p>
  </aside>
</section>
```

Utilisez `h1` pour la couverture et `h2` pour les diapositives de contenu si cela convient à votre mise en page. Les diapositives de couverture et de conclusion comptent exactement comme les autres. Vous pouvez ajouter librement des classes supplémentaires telles que `cover` pour le style.

## 2. Étapes et navigation

### Attributs d’étape

Une étape dévoile du contenu supplémentaire au sein d’une même diapositive ou en modifie l’apparence. **L’étape 0 correspond à l’état initial.** Une diapositive dotée de `data-steps="2"` possède trois états : étape 0 (vue initiale), étape 1 (première apparition) et étape 2 (deuxième apparition).

| Attribut | Signification | Défini par |
| --- | --- | --- |
| `data-steps` | Nombre d’étapes après la vue initiale, `N`. Utilisez `0` ou omettez l’attribut sur les diapositives sans étapes. | Auteur |
| `data-step` | Étape actuelle, entier compris entre `0` et `N`. Mettez-le à jour sur la diapositive active à chaque changement d’étape. | Script de la présentation |
| `data-at` | Étape à laquelle un élément apparaît pour la première fois. L’élément reste visible tant que l’étape actuelle est supérieure ou égale à ce nombre. Plusieurs éléments peuvent partager la même étape. | Auteur |

OverPoint lit `data-step` et `data-steps` pour suivre la position et afficher l’aperçu Suivante, tandis que le script de la présentation se charge d’afficher et de masquer les éléments. Le script de départ applique l’attribut `hidden` à tout élément dont `data-at` est strictement supérieur à l’étape actuelle.

**Recommandé** — Placez `data-at` sur chaque élément dévoilé progressivement. `data-steps` est alors égal à la valeur maximale de `data-at` sur la diapositive, ou supérieur si [le CSS utilise des étapes ultérieures](#mise-en-évidence-et-remplacement-par-étape). Comme le balisage indique explicitement l’étape d’apparition de chaque élément, les éditeurs et les outils d’IA peuvent ajouter ou réordonner des étapes sans analyser le script de la présentation. Les présentations dotées d’une logique d’apparition personnalisée peuvent omettre `data-at`.

### Mise en évidence et remplacement par étape

`data-at` ne fait qu’ajouter du contenu. Pour mettre en évidence, remplacer ou masquer un élément à une étape donnée, utilisez l’attribut `data-step` de la diapositive dans un sélecteur CSS. Le script de la présentation tient déjà cet attribut à jour : aucun autre script ni attribut n’est nécessaire.

```css
/* Met en évidence la première ligne à l’étape 1 et la deuxième à l’étape 2. */
#results[data-step="1"] .first,
#results[data-step="2"] .second { background: #fff1c2; }

/* N’affiche l’indice qu’à l’étape 1. */
#results:not([data-step="1"]) .hint { visibility: hidden; }
```

Comptez aussi ces étapes dans `data-steps` : cette diapositive exige `data-steps="2"` même si aucun de ses éléments ne porte `data-at`.

### Navigation au clavier et fragment d’URL

Le script de la présentation doit respecter ces règles afin que la navigation se comporte de manière identique dans OverPoint et dans un navigateur :

1. **Flèche droite (Obligatoire)** — Avancer d’une étape. À la dernière étape, ouvrir la diapositive suivante à l’étape 0.
2. **Flèche gauche (Obligatoire)** — Reculer d’une étape. À l’étape 0, ouvrir la diapositive précédente à sa dernière étape.
3. **S’arrêter aux deux extrémités (Obligatoire)** — Ne pas boucler de la dernière diapositive vers la première ; le bouclage empêche OverPoint de détecter la fin de la présentation.
4. **Mettre à jour l’état immédiatement (Obligatoire)** — Mettre à jour simultanément le contenu visible, `is-active` et `data-step` dès qu’un déplacement commence, même si une transition visuelle est encore en cours.
5. **Synchroniser le fragment d’URL (Recommandé)** — Utiliser des numéros de diapositives commençant à `#1`. Lire `location.hash` au chargement ainsi que lors de l’événement `hashchange`, ouvrir la diapositive correspondante à l’étape 0 et maintenir le fragment synchronisé lors des changements de diapositive afin qu’OverPoint puisse accéder directement à une diapositive éloignée. Prendre aussi en charge les fragments d’identifiant (`id`) de diapositive tels que `#time-plan` permet de créer des liens internes entre diapositives (en réécrivant ensuite le numéro de diapositive dans l’URL).

Gérez la navigation au clavier sur l’événement `keydown` :

- Autorisez les événements clavier synthétiques même lorsque `event.isTrusted` vaut `false`, car OverPoint rejoue les touches fléchées par programmation.
- N’interceptez pas les champs de formulaire (`input`, `textarea`, `select`, `button`, `[contenteditable]`), la composition de texte via un éditeur de méthode de saisie (`event.isComposing`), les raccourcis utilisant une touche de modification (`metaKey`, `ctrlKey`, `altKey`), ni la touche `Enter`, qui ouvre le lien ayant le focus.
- Vous pouvez associer `Space`, `PageDown` et `ArrowDown` à l’étape suivante, `PageUp` et `ArrowUp` à l’étape précédente, ainsi que `Home` et `End` à la première et à la dernière position.

### Comportement de l’aperçu Suivante

L’aperçu **Suivante** d’OverPoint affiche le résultat d’un seul appui sur la flèche droite. Voici les cinq positions de la [présentation de départ](../examples/starter.html) :

| Position | Vue actuelle | Aperçu Suivante |
| --- | --- | --- |
| Diapositive 1 | Couverture | Diapositive 2 avec sa question et son introduction |
| Diapositive 2 · 0/2 | Question et introduction | 5 premières minutes dévoilées |
| Diapositive 2 · 1/2 | 5 premières minutes dévoilées | 15 minutes suivantes dévoilées |
| Diapositive 2 · 2/2 | Les deux blocs de temps | Diapositive 3, diapositive de conclusion |
| Diapositive 3 | Diapositive de conclusion | Message de fin de la présentation |

## 3. Notes du présentateur

### Règles de rédaction

Les notes du présentateur sont rattachées à une diapositive et restent identiques à toutes les étapes de cette diapositive.

- **Obligatoire** — Placez les notes dans un unique élément `<aside class="notes">` à l’intérieur de la diapositive. Omettez cet élément lorsqu’il n’y a pas de notes ; OverPoint le crée automatiquement dès que vous saisissez une note pour la première fois.
- **Obligatoire** — Masquez les notes dans le navigateur et sur l’écran du public à l’aide de la règle CSS ci-dessous, afin qu’elle couvre également les notes ajoutées ultérieurement dans l’éditeur.
- **Recommandé** — Ajoutez l’attribut `hidden` lorsque vous écrivez des notes à la main. Utilisez du texte brut pour une ligne unique, `<br>` pour un retour à la ligne et `<p>` pour des paragraphes (les retours à la ligne bruts du code HTML sont réduits à de simples espaces). OverPoint maintient toute note marquée `hidden` invisible dans toutes les vues de diapositives, même si une règle CSS comme `aside { display: block !important }` venait normalement supplanter `hidden`.

```css
.notes { display: none !important; }
```

En Vue Présentateur, les notes de l’exemple de la section 1 s’affichent sur trois lignes réparties en deux paragraphes :

```text
Demander à l’équipe comment elle répartirait le temps.
Attendre une réponse avant d’afficher la première étape.

À la deuxième étape, demander à quelqu’un de porter la décision.
```

### Enregistrement des modifications et partage

- **Enregistrement des modifications** — OverPoint reconstruit le contenu d’une note modifiée à partir de texte brut : une seule ligne devient du texte échappé, et plusieurs lignes utilisent `<p>` et `<br>`. OverPoint peut afficher les puces d’une liste existante, mais la modification du texte de la note peut supprimer le balisage de liste d’origine, les liens et la mise en forme en ligne.
- **Partage d’une présentation** — Les notes masquées demeurent dans le code source du fichier. Avant d’envoyer un fichier `.html` à un auditoire ou de le publier sur le Web, choisissez **Fichier → Exporter en HTML sans les notes…** dans OverPoint pour créer une copie sans les notes. Lorsqu’un script fournit les notes (par exemple `OverPointDeck.notes`), elles ne peuvent pas être retirées du fichier ; OverPoint ne crée alors pas de copie et vous en indique la raison. Un [PDF](#impression-et-pdf) ne contient pas les notes.

## 4. Exécution et édition du code source

### Trois vues et synchronisation

OverPoint charge le même document OPHTML dans trois vues web : **présentateur**, **public** et aperçu **Suivante**. Conservez un nombre et un ordre de diapositives strictement identiques dans ces trois vues.

- **Mise en page et format d’image** — La présentation de départ ajuste une scène au format 16∶9 dans la fenêtre avec des marges si nécessaire, mais n’importe quel format d’image fonctionne. Donnez à chaque diapositive `position: relative` ou `position: absolute` sur toute la surface de la scène afin que les objets de l’éditeur restent ancrés à cette diapositive.
- **Mise à l’échelle adaptative** — Le contenu d’une diapositive doit conserver ses proportions quelle que soit la taille de la fenêtre. Définissez par exemple la propriété `font-size` de la scène en unités de fenêtre (`min(1vw, 1.77778vh)` pour du 16∶9) avec des dimensions internes en `em`, ou redimensionnez d’un seul bloc une scène de taille fixe en `px`.
- **Rendu déterministe et synchronisation du pointeur** — Évitez de modifier l’ordre ou la structure des diapositives selon l’heure courante ou un tirage aléatoire sans graine fixe. Pour les effets interactifs devant apparaître simultanément sur les deux écrans, gérez les événements de pointeur en JavaScript plutôt que de compter uniquement sur la pseudo-classe CSS `:hover`.
- **Script exécuté trois fois** — Chaque vue exécute le script de la présentation de son côté, et toutes trois partagent le même `localStorage`. Évitez tout ce qui ne doit se produire qu’une fois, comme l’envoi de données à un serveur ou l’incrémentation d’un total enregistré.
- **Médias et animations dans l’aperçu** — Le son n’est joué que par la vue du public ; la vue du présentateur et l’aperçu Suivante sont automatiquement coupés. Dans l’aperçu Suivante, les transitions et les animations en boucle infinie sont stabilisées pour que l’aperçu reste fixe. Dans cet aperçu, `matchMedia('(prefers-reduced-motion: reduce)')` correspond également : un script qui respecte ce réglage peut donc afficher directement l’état final.
- **Plein écran** — Lorsqu’une présentation appelle `requestFullscreen()`, par exemple depuis son propre bouton plein écran, OverPoint lance le diaporama. L’appel n’a aucun effet pendant le diaporama. Dans un navigateur web, il fonctionne comme d’habitude.
- **Alignement avec le code source et modifiabilité** — Écrivez les balises ouvrante et fermante de chaque diapositive directement dans le fichier. Créer, supprimer ou réordonner dynamiquement des diapositives à l’exécution peut empêcher l’éditeur de faire correspondre les diapositives au code source (mettez plutôt à jour vos graphiques et composants dynamiques à l’intérieur de diapositives existantes). L’enregistrement de modifications exige un fichier local UTF-8 accessible en écriture ; les adresses web s’ouvrent uniquement en mode présentation. Comme l’éditeur IA intégré travaille sur une copie isolée du fichier HTML, conservez dans ce même fichier tout le CSS et le JavaScript qu’il doit pouvoir modifier.

### Impression et PDF

**Recommandé** — Faites en sorte que chaque diapositive occupe sa propre page à l’impression. Un navigateur n’imprime que ce qui est visible : sans une telle règle, seule la diapositive active est imprimée. La [présentation de départ](#9-code-complet-de-la-présentation-de-départ) utilise `@page` et `@media print` dans son CSS et, lors de l’événement `beforeprint`, affiche toutes les diapositives, chacune à sa dernière étape.

Dans OverPoint, **Fichier → Exporter en PDF…** place chaque diapositive sur sa propre page, à sa dernière étape, même dans une présentation sans règles d’impression. Les notes du présentateur n’y figurent pas.

Pour créer un PDF dans un navigateur web, ouvrez la copie `.html`, choisissez **Imprimer**, puis enregistrez au format PDF. Les notes du présentateur ne sont pas imprimées. Si le navigateur n’adopte pas le format de page de la présentation, choisissez un papier en orientation paysage.

### Objets de l’éditeur

Un objet de l’éditeur est un élément placé à l’intérieur d’une diapositive qu’OverPoint crée et suit dans le fichier source à l’aide de deux attributs :

| Attribut | Signification |
| --- | --- |
| `data-overpoint` | Type d’objet. La version 1.0 définit `text` (zone de texte), `picture` (image intégrée), `video` (vidéo), `table` (tableau modifiable), `shape` (rectangle ou ellipse), `line` (ligne ou flèche) et `image` (espace réservé décrivant une image à ajouter plus tard). Les versions ultérieures pourront ajouter d’autres types. |
| `data-overpoint-id` | Identifiant unique à l’échelle du document permettant de retrouver l’objet dans le code source. |

OverPoint positionne les objets de l’éditeur en absolu dans leur diapositive, en enregistrant `left`, `top` et `width` en pourcentages dans l’attribut `style`. Les formes, les lignes et les espaces réservés `image` enregistrent également `height` en pourcentage.

- **Contenu de la diapositive et objets** — Rédigez le contenu d’une diapositive en HTML ordinaire (titres, paragraphes, listes, tableaux), mis en page par le CSS de la présentation. Dans OverPoint, un double-clic permet de réécrire ce texte sur place, sauts de ligne `<br>` compris. Si un élément mêle du texte à d’autres éléments, comme `<strong>` ou `<img>`, chaque portion de texte située entre eux se réécrit séparément. Les liens, les boutons, les champs de formulaire, les `<pre>` et le texte que produit un script se modifient avec l’éditeur IA intégré ou dans le code source. Seuls les objets de l’éditeur peuvent être déplacés, redimensionnés, mis en forme et supprimés à la main. Ne transformez pas pour autant tout le contenu en objets : un objet reste à sa position fixe, si bien que la mise en page ne s’adapte plus lorsque le texte change.
- **Corps du texte** — Une nouvelle zone de texte ou un nouvel espace réservé reprend la taille du texte courant de la diapositive, en réutilisant la déclaration `p` ou `li` de la présentation lorsqu’elle produit la même taille (par exemple `2.25em`, `2.1vw`, ou `40px` sur une scène redimensionnée d’un bloc). Sinon, OverPoint utilise `em` lorsque le texte s’adapte à la fenêtre, et `px` uniquement pour du texte de taille fixe.
- **Images (`picture`)** — Contient une unique balise `<img>` dont l’attribut `src` est une URL `data:` afin que la présentation tienne toujours en un seul fichier. La hauteur suit automatiquement la largeur.
- **Vidéos (`video`)** — Contient un élément `<video>`. L’attribut `poster` est une URL `data:` de la première image. L’attribut `src` est une URL `data:` pour les vidéos de 50 Mo ou moins, ou un chemin relatif vers un fichier plus volumineux dans le dossier de la présentation ou un sous-dossier.
- **Tableaux (`table`)** — Contient une balise `<table>` ajoutée dans OverPoint ou collée sur la diapositive. Chaque cellule peut être réécrite sur place d’un double-clic, et les rangs et les colonnes peuvent être ajoutés ou supprimés, sauf si le tableau contient des cellules fusionnées.
- **Formes (`shape`)** — Rectangle ou ellipse dessiné par le CSS de l’élément lui-même. `background` définit le remplissage, `border` le contour et `border-radius` l’arrondi des angles (`50%` pour une ellipse). Un élément `<span>` contient le texte, qui peut être réécrit sur place d’un double-clic.
- **Lignes et flèches (`line`)** — Contient un élément `<svg>` intégré dont la `<line>` relie deux coins opposés de l’élément, ses extrémités étant exprimées en pourcentages. La propriété `color` de l’élément définit la couleur de la ligne, `stroke-width` sur la `<line>` son épaisseur, et des éléments `<marker>` du même `<svg>` dessinent les pointes de flèche. Une ligne horizontale a une `height` de `0%` et une ligne verticale une `width` de `0%` ; pour s’afficher, le `<svg>` doit donc avoir `min-width: 1px`, `min-height: 1px` et `overflow: visible`.
- **Titres** — Une zone de texte peut être un élément de titre. Le titre qu’OverPoint ajoute à une nouvelle diapositive est un `<h2>` (ou le niveau de titre utilisé sur les autres diapositives) et constitue lui aussi un objet `data-overpoint="text"`.
- **Propriétés supplémentaires et préservation** — Toute propriété propre à un type d’objet se place dans des attributs `data-overpoint-…` sur cet élément. Réservez ces attributs aux objets de l’éditeur : conservez leurs identifiants et leurs positions lors des modifications, attribuez de nouveaux identifiants uniques en cas de duplication et retirez les attributs `data-overpoint*` lorsque vous remplacez un espace réservé `image` par son contenu définitif. Si une version d’OverPoint ne reconnaît pas un type d’objet, elle affiche l’élément tel quel, désactive son édition directe et laisse son code source intact.

### Ajout et suppression de diapositives

- **Ajout d’une diapositive** — OverPoint insère la nouvelle diapositive juste après la diapositive active, en reprenant la balise de celle-ci ainsi que les classes communes à toutes les diapositives du fichier (sans `is-active`) afin que le CSS et le script de la présentation la reconnaissent. Il lui attribue un `id` unique `slide-N` et un objet `text` de titre, puis recharge la présentation car les scripts comptent généralement les diapositives au chargement. Lorsque le script de la présentation repère les diapositives grâce à des numéros `data-slide` consécutifs, OverPoint renumérote les diapositives qui suivent. Si la présentation ne comptabilise pas le nouvel élément comme une diapositive, ou si la nouvelle diapositive rompt la suite de numéros consécutifs dans les `id` par laquelle le script repère les diapositives, OverPoint laisse le fichier inchangé et en indique la raison.
- **Suppression d’une diapositive** — OverPoint retire l’élément de diapositive ainsi que le saut de ligne qui le précède, et refuse de supprimer la dernière diapositive restante. Les numéros figurant dans `data-slide` et `id` sont traités comme lors de l’ajout d’une diapositive. Si un script de la présentation ou une autre diapositive fait référence à des éléments du DOM ou à des `<defs>` SVG situés dans la diapositive supprimée, OverPoint peut laisser un élément masqué `data-overpoint-stub` vidé de son texte et de ses notes afin que les diapositives restantes continuent de fonctionner. Si la diapositive supprimée portait l’unique classe `is-active` du fichier, OverPoint déplace `is-active` sur la diapositive suivante (ou sur la précédente en fin de présentation) afin qu’exactement une diapositive reste active au démarrage, puis recharge la présentation.
- **Modèle de nouvelle présentation** — **Fichier → Nouveau** crée une présentation OPHTML 1.0 minimale contenant une diapositive de couverture dotée de zones de texte modifiables pour le titre et le sous-titre, une feuille de style de base pour les titres et le corps de texte, ainsi que le même script de navigation et les mêmes règles d’impression que la présentation de départ.

## 5. Extensibilité et gestion des versions

Ces règles garantissent que les présentations OPHTML créées aujourd’hui resteront valides dans les futures versions et que les versions actuelles d’OverPoint peuvent afficher des présentations écrites pour des versions ultérieures. Elles s’appliquent à OverPoint, aux auteurs et à tout outil modifiant une présentation, y compris les éditeurs IA.

### Noms réservés

| Réservé à OPHTML | Utilisé en 1.0 |
| --- | --- |
| `data-overpoint` et tout attribut commençant par `data-overpoint-` | `data-overpoint`, `data-overpoint-id`, `data-overpoint-skip`, `data-overpoint-stub`, `data-overpoint-version` |
| Objet global `window.OverPointDeck` | L’[API de moteur de diapositives personnalisé](#6-api-de-moteur-de-diapositives-personnalisé) |
| Variables globales commençant par `__overpoint` ou `__OVERPOINT`, et éléments nommés `overpoint-…` | Objets d’exécution injectés pendant l’affichage d’une présentation (jamais enregistrés dans le fichier) |

Les noms courts introduits en 1.0 restent inchangés : les classes `slide`, `is-active` et `notes`, ainsi que les attributs `data-title`, `data-section`, `data-steps`, `data-step` et `data-at`. **Tout nom ajouté après la version 1.0 commencera par `data-overpoint-`.** Aucune version ultérieure n’attribuera de signification particulière à une autre classe ou à un autre attribut, laissant tous les autres noms libres pour votre propre balisage (pour vos données personnalisées, choisissez votre propre préfixe tel que `data-acme-…`).

### Portée des attributs

Chaque attribut OPHTML se place directement sur l’élément qu’il décrit, selon trois portées :

| Portée | Élément | Défini en 1.0 |
| --- | --- | --- |
| Présentation | `<html>` | `data-overpoint-version` |
| Diapositive | Élément de diapositive (ou élément masqué de remplacement) | `id`, `data-title`, `data-section`, `data-steps`, `data-step`, `data-overpoint-skip`, `data-overpoint-stub` |
| Objet / élément | Élément à l’intérieur d’une diapositive | `data-at`, `data-overpoint`, `data-overpoint-id` |

Les versions futures étendront OPHTML en ajoutant des attributs dans l’une de ces portées ou en introduisant de nouveaux types d’[objets de l’éditeur](#objets-de-léditeur). Les valeurs sont des entiers en texte brut, des mots-clés ou des chaînes courtes ; les indicateurs booléens s’activent par la simple présence de l’attribut, à la manière de `hidden`.

### Noms inconnus

- **Lecture** — Ignorez tout attribut `data-overpoint-…`, toute valeur d’attribut ou tout type d’objet inconnu. Ne rejetez jamais une présentation en raison d’une extension non reconnue.
- **Édition** — Conservez tels quels les attributs et objets non reconnus. Déplacez les attributs avec leur élément lors du réordonnancement ou de la copie de diapositives ; dans une copie, ne modifiez que `id` et `data-overpoint-id`.
- **Script de la présentation** — Laissez les attributs `data-overpoint-…` intacts dans le DOM. `data-step` est le seul attribut mis à jour par le script d’une présentation.

### Règles de version

`data-overpoint-version` indique la version cible de la spécification OPHTML sous la forme `major.minor` (majeure.mineure) :

- **Version mineure** — Peut ajouter des noms dans l’espace réservé, de nouvelles valeurs ou de nouveaux types d’objets tout en conservant intactes les règles existantes. Une présentation 1.0 est une présentation 1.x valide, et un lecteur 1.0 affiche une présentation 1.x en ignorant simplement les ajouts.
- **Version majeure** — Peut modifier la signification de règles existantes. Un lecteur ouvre malgré tout une version majeure supérieure en appliquant l’ordre de détection de repli décrit à la [section 7](#7-compatibilité-avec-les-présentations-existantes).
- **Version absente** — Lue selon ce même ordre de détection de repli.

OverPoint lit `data-overpoint-version` et transmet cette information à l’éditeur IA intégré. Il ne fait pas varier son comportement de chargement selon la version à l’heure actuelle.

## 6. API de moteur de diapositives personnalisé

Les présentations reposant sur `<canvas>`, WebGL ou un framework JavaScript sur mesure qui n’utilisent pas de sections `.slide` classiques peuvent exposer `window.OverPointDeck`, comme illustré dans [`api.html`](../examples/api.html). N’implémentez que les fonctions dont vous avez besoin ; les présentations classiques utilisant `.slide` peuvent omettre complètement cet objet.

```js
window.OverPointDeck = {
  count: () => 24,                                // Nombre total de diapositives
  state: () => ({ index: 3, step: 1, steps: 7 }), // Quatrième diapositive, étape 1 sur 7
  goto: (index, step) => { /* Aller à cette diapositive et cette étape */ },
  next: () => { /* Avancer d'une étape */ },
  prev: () => { /* Reculer d'une étape */ },
  title: index => 'Titre de la diapositive',
  section: index => 'Nom de la section',
  notes: index => 'Notes du présentateur',
};
```

| Fonction | Contrat |
| --- | --- |
| `count()` | Renvoie le nombre total de diapositives. Si elle est omise, OverPoint consulte `state().count`, puis compte à défaut les éléments de diapositive dans le HTML. |
| `state()` | Renvoie `{ index, step, steps }` de façon synchrone. L’indice `index` de la diapositive **commence à zéro**, `step` désigne l’étape actuelle et `steps` le nombre d’étapes après la vue initiale. Fournissez ces trois champs lorsque vous implémentez `state()`. |
| `goto(index, step)` | Accède directement à la diapositive et à l’étape demandées — par exemple, `goto(1, 2)` sélectionne la deuxième diapositive à l’étape 2. |
| `next()`, `prev()` | Avance ou recule d’une étape selon les règles de la section 2. |
| `title(index)`, `section(index)`, `notes(index)` | Renvoie le titre de la diapositive, le nom de sa section ou les notes du présentateur sous forme de chaîne de caractères. |

- **Navigation asynchrone** — Si `goto()`, `next()` ou `prev()` s’exécute de manière asynchrone, renvoyez une `Promise` résolue une fois que `state()` reflète la nouvelle position. L’aperçu Suivante attend la résolution de cette promesse.
- **Changements de position** — OverPoint lit `state()` après chaque action de l’utilisateur et une fois par seconde. Une présentation qui avance d’elle-même n’a rien à signaler.
- **Compatibilité ascendante** — OverPoint n’appelle que les fonctions définies sur l’objet, ce qui permettra aux versions futures d’ajouter des méthodes facultatives sans casser les présentations existantes. Ignorez tout argument inattendu ; de même, OverPoint ignore les champs inconnus dans les valeurs de retour.
- **Édition du code source** — L’édition directe du fichier source nécessite toujours des éléments de diapositive correspondants dans le HTML.

## 7. Compatibilité avec les présentations existantes

### Ordre de détection

OverPoint reconnaît également les présentations conçues pour d’autres outils HTML (tels que Reveal.js ou Swiper). Le tableau ci-dessous détaille son ordre de recherche ; lorsque plusieurs sources définissent un même champ, la première correspondance l’emporte sur les suivantes.

| Champ | Lecture par OverPoint |
| --- | --- |
| Diapositives | Teste `.reveal .slides > section` → `.slide` → `[data-slide]` → `.swiper-slide` → les structures `section` courantes (`main > section`, etc.). Retient le premier sélecteur correspondant et ne compte que les éléments de plus haut niveau. `.slide` et `[data-slide]` exigent au moins une correspondance ; les autres en exigent au moins deux. |
| Diapositive active | Recherche une unique diapositive portant une classe active (`is-active`, `active`, `present`, `current`, etc.). À défaut, estime la diapositive occupant la plus grande surface visible dans la fenêtre. |
| Titre | `OverPointDeck.title(i)` → `data-title` non vide → premier `h1`, `h2` ou `h3` dans l’ordre du document → `aria-label`. Utilise par défaut le numéro de la diapositive si aucun titre n’est trouvé. |
| Nom de section | `OverPointDeck.section(i)` → `data-sec` → `data-section` |
| Notes | `OverPointDeck.notes(i)` → `data-notes` sur la diapositive (une valeur vide signifie qu’il n’y a pas de notes) → éléments de notes à l’intérieur de la diapositive (`.notes`, `.speaker-notes`, `.speakernotes`, `[data-speaker-notes]`, `[role="note"]`). |
| Étapes | Lorsque `data-step` est absent, compte les éléments `.fragment` dotés d’une classe telle que `visible`, `is-visible`, `shown` ou `active` pour déterminer l’étape actuelle. Lorsque `data-steps` est également absent, compte `.fragment` pour obtenir le total. |
| Version du format | Lit `data-overpoint-version` sur `<html>` ; toute valeur est acceptée. |
| Anciens noms | Lit `data-webpoint`, `data-webpoint-id`, `data-webpoint-version` et `WebPointDeck` de manière identique à `data-overpoint` et `OverPointDeck`. |

### Cas où les notes ne sont pas modifiables

Si les notes du présentateur s’affichent en Vue Présentateur mais ne peuvent pas être modifiées directement, vérifiez les points suivants :

- La présentation définit `OverPointDeck.notes(i)`, qui fournit les notes par script et désactive l’édition directe.
- Une diapositive comporte plusieurs éléments de notes ; OverPoint peut les lire ensemble mais ne peut pas déterminer quel élément réécrire.
- La note affichée diffère de celle présente dans le fichier pour cette diapositive (par exemple lorsqu’un script réécrit les notes à l’exécution ou réordonne des diapositives dépourvues d’attribut `id`).

Pour activer l’édition directe, regroupez les notes dans un unique élément `<aside class="notes" hidden>` par diapositive et retirez les attributs `data-notes` ou fonctions `notes(i)` concurrents.

### Présentations créées avec WebPoint

OverPoint s’appelait **WebPoint** jusqu’à la version 0.1.1, et les attributs du format commençaient par `data-webpoint` et `WebPointDeck`. Les présentations existantes n’ont besoin d’aucune modification : OverPoint conserve intacts les anciens noms d’attributs sur les objets existants et utilise `data-overpoint` pour les nouveaux objets ajoutés, si bien que les deux peuvent coexister dans un même fichier. Utilisez toujours `data-overpoint` et `OverPointDeck` dans vos nouvelles présentations. Lorsque `OverPointDeck` et `WebPointDeck` sont tous deux présents, `OverPointDeck` est prioritaire.

## 8. Liste de vérification et invite pour l’IA

### Liste de vérification avant présentation

- [ ] Ouvrez le fichier dans un navigateur web : seule la première diapositive est visible et les deux touches fléchées fonctionnent.
- [ ] Vérifiez que la liste des diapositives d’OverPoint affiche le bon nombre de diapositives, le bon ordre, les titres et les noms de section.
- [ ] Assurez-vous que l’attribut `id` de chaque diapositive est unique et que `data-steps` est le numéro de sa dernière étape, de sorte que chaque appui sur la flèche droite change quelque chose.
- [ ] Sélectionnez une diapositive dans la liste (elle s’ouvre à l’étape 0), franchissez toutes les étapes d’une diapositive jusqu’à la suivante, puis appuyez sur la flèche gauche pour vérifier le retour à la dernière étape de la diapositive précédente.
- [ ] Vérifiez que l’aperçu Suivante correspond exactement à un appui sur la flèche droite et que la navigation s’arrête aux deux extrémités de la présentation.
- [ ] Confirmez que les notes du présentateur correspondent à la diapositive active et restent masquées sur l’écran du public ainsi que dans le navigateur.
- [ ] Sur une copie, modifiez une note existante et ajoutez une note à une diapositive qui n’en a pas ; enregistrez puis rouvrez le fichier pour vérifier les sauts de ligne et les paragraphes.
- [ ] Ajoutez une zone de texte et redimensionnez la fenêtre pour vérifier que sa position relative et son échelle sont préservées.
- [ ] Ouvrez l’aperçu avant impression dans un navigateur web et vérifiez que chaque diapositive occupe sa propre page.
- [ ] Supprimez les notes privées du présentateur de toute copie `.html` destinée à être partagée à l’extérieur.

### Invite pour les outils d’IA externes

Dans OverPoint, appuyez sur **⌘K** pour modifier directement votre présentation à l’aide du volet d’IA intégré. Lorsque vous générez une présentation OPHTML avec un outil d’IA externe (tel que ChatGPT ou Claude), joignez la [présentation de départ](../examples/starter.html) ou collez son code depuis la [section 9](#9-code-complet-de-la-présentation-de-départ), décrivez votre sujet et votre public, puis ajoutez cette consigne :

> Crée un fichier HTML unique encodé en UTF-8 conforme au format OPHTML 1.0 en reprenant la structure, le script de navigation et les règles d’impression de la présentation de départ ci-jointe. Conserve `data-overpoint-version="1.0"` sur `<html>` et garde tout le CSS et le JavaScript intégrés dans le fichier. Écris chaque diapositive directement dans le code source sous la forme d’un élément `<section class="slide">` doté d’un `id` unique, en appliquant `is-active` uniquement à la diapositive active. Donne un titre à chaque diapositive, place les notes du présentateur dans un unique élément `<aside class="notes" hidden>` par diapositive et masque les notes en CSS (`.notes { display: none !important; }`). Indique le nombre d’étapes après la vue initiale dans `data-steps`, l’étape d’apparition de chaque élément dans `data-at` et l’étape courante commençant à zéro dans `data-step`. Pour mettre en évidence ou remplacer un élément à une étape donnée, utilise du CSS fondé sur le `data-step` de la diapositive. Avance et recule d’une étape à la fois avec les flèches droite et gauche, arrête la navigation aux deux extrémités et prends en charge les fragments d’URL numérotés à partir de `#1`. N’ajoute aucun attribut `data-overpoint*` autre que ceux présents dans la présentation de départ, et vérifie que le fichier fonctionne de façon autonome dans un navigateur web.

## 9. Code complet de la présentation de départ

Voici le code source intégral de [`starter.html`](../examples/starter.html), avec la feuille de style, le script de navigation et les règles d’impression décrits plus haut. Enregistrez-le en `.ophtml` ou en `.html`, puis remplacez les diapositives contenues dans `<main>` par les vôtres.

<!-- code: ../examples/starter.html -->

## 10. Licence

Copyright © 2026 OverPoint. Le texte de cette spécification OPHTML est publié sous licence [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), et la présentation de départ ainsi que les extraits HTML, CSS et JavaScript de ce document sont publiés sous licence [MIT No Attribution (MIT-0)](license.fr.md) (à l’exclusion des marques et éléments de marque OverPoint). Chacun peut librement créer des présentations et développer des éditeurs, visionneuses ou outils d’IA compatibles avec OPHTML sans redevance.
