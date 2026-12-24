# Plateau de fruits de mer

Page web pensée pour iPhone, pour composer un plateau de fruits de mer pour Jeremy et Perrine.

- Huîtres par 3, avec choix de la taille (n°5 à n°0) ou l'option « les plus chères »
- Crevettes (les plus chères) par 6, langoustines, demi-homard, langouste, crabe
- Tataki de thon, sashimis de saumon et ceviche de sériole (Côté Mer Style), au poids, par 100 g
- Caviar, aïoli et mayonnaise
- Croquis noir et blanc d'un plateau rectangulaire à bord ondulé, qui se remplit des icônes choisies, avec les sauces à côté
- Jauge en haut : « Là y a rien ma belle », « On a faim là », « Pour deux humains normalement constitués », « Ça devient excitant », « Go crédit Cofinoga » (le demi-homard, la langouste et le caviar mènent directement au dernier palier)
- Bouton « Partager mon plateau » : génère un PDF et ouvre la feuille de partage de l'iPhone (WhatsApp)

## Utilisation

Tout est dans `index.html`, un seul fichier autonome. Ouvrez-le dans un navigateur, ou hébergez-le tel quel (GitHub Pages, par exemple).
Le PDF est généré dans le navigateur avec jsPDF, chargé depuis cdnjs. Les polices (Young Serif, Figtree) viennent de Google Fonts.

## Sources

- `src/template.html` : la page, avec un emplacement `<!--SPRITE-->` pour les icônes
- `src/build_sprite.py` : génère les icônes dessinées à la main (`sprite.svgfrag`)

Pour reconstruire `index.html` :

```
python3 src/build_sprite.py
python3 -c "t=open('src/template.html').read();open('index.html','w').write(t.replace('<!--SPRITE-->',open('sprite.svgfrag').read()))"
```

Les icônes et le plateau sont dessinés pour ce projet. Ils ne reprennent aucune image tierce.
