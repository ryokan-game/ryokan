# Ryōkan 良寛

Jeux de calme et d'attention avec l'esprit et le cœur, dans le village du moine Ryōkan. Pour la carte EEG NeuroPawn Knight Board et une ceinture cardiaque de poitrine.

**NeuroPawn Knight Board** : <https://www.neuropawn.tech/> · communauté : <https://discord.gg/Z4nXJreqXu>

- **Temari** (calme) : le temari est une balle brodée à la main. Elle reste immobile sur l'horizon et se colore tant que l'Alpha de la nuque (O1, O2, Pz) reste haut par rapport à ton repos ; la neige et le vent s'apaisent avec l'esprit.
- **Lanterne** (concentration) : une lanterne de papier immobile au centre s'allume tant que l'esprit reste sur une petite tâche silencieuse, c'est-à-dire quand l'Alpha de la nuque baisse et que la Thêta du front monte plus que celle de la nuque. Le poids des deux mesures s'adapte à toi partie après partie. Toutes les 15 secondes de bonne lumière, une clochette sonne.
- **Souffle** (biofeedback cardiaque) : suis la lune qui guide la respiration, ou cherche toi-même le moyen de te calmer. Avec une ceinture cardiaque le paysage répond au pouls, des lucioles et des étoiles marquent les moments où le cœur ralentit, et à la fin tu vois comment ton pouls a changé. Le casque n'est pas nécessaire ; si tu le portes, le rapport montre aussi comment les ondes du cerveau ont changé pendant la séance.
- **Journal** : tes parties une à une, un calendrier des jours de jeu et l'évolution dans le temps, avec une note personnelle pour chaque partie, et la collection des balles brodées.

Interface en italien, anglais, français et espagnol. Fonctionne sur des écrans de 800×600 à la 4K, en fenêtre ou en
plein écran (F11). Le guide complet est `Guide_Ryokan_FR.pdf` (en italien `Guida_Ryokan_IT.pdf`, en anglais
`Ryokan_Guide_EN.pdf`, en espagnol `Guia_Ryokan_ES.pdf`).

## Ce qu'est Ryōkan, et ce qu'il n'est pas

Ryōkan s'appuie sur des études publiées et dit lesquelles. Chaque jeu récompense une mesure que la littérature relie
à l'état qu'il entraîne : l'Alpha de la nuque pour le calme vigilant, la Thêta du front avec l'Alpha de la nuque qui
baisse pour l'attention sur une tâche, l'onde du pouls avec la respiration lente pour le Souffle. Le guide cite les
études derrière chaque choix et dit quand un nombre (un seuil, une durée, un poids) est un choix de conception et non
un résultat.

Il ne promet pas plus que ces études ne le permettent. Il ne prétend pas entraîner le cerveau, augmenter
l'intelligence, soigner l'anxiété ni apprendre à méditer, et il ne résume pas la séance en un score de calme ou de
concentration : les études montrent que la même onde peut vouloir dire des choses différentes (plus de Thêta peut
être de l'attention ou de la somnolence). Les rapports comparent chaque séance seulement à ton repos, expliquent en
termes simples les possibilités les plus courantes et te laissent juger. Les passages du signal perturbés par les
yeux, les muscles et les mouvements sont reconnus et exclus, et un test d'honnêteté (en mode développeur) vérifie que la récompense suit
vraiment l'esprit et non le hasard. Le jeu fonctionne sans internet et les enregistrements restent sur ton ordinateur.

## Ce qu'il faut

- **Ordinateur** : Windows 10 ou 11 64 bits, Linux 64 bits (x86_64) ou macOS. Un port USB, un écran de 800×600 ou plus. Pendant le jeu, utilise le portable sur batterie (conseil de NeuroPawn).
- **EEG** : NeuroPawn Knight Board dans la variante **IMU** (8 canaux et capteur de mouvement), casque rigide NeuroPawn (tailles S 48-52, M 52-58, L 58-64 cm), électrodes à pointes sèches, avec gel ou coupelles dorées avec pâte, pince au lobe, câble USB-C de données. Positions : O1, O2, Pz, Cz, Fz, AF7, AF8, FCz (Cz, AF7 et AF8 peuvent ne pas être montées).
- **Ceinture cardiaque** (pour le biofeedback du Souffle ; sans elle la lune guide la respiration sans récompense) : toute ceinture avec le service standard Bluetooth du pouls (Bluetooth Low Energy), ou une ceinture ANT+ avec une clé USB ANT+. Essayées en Bluetooth et en ANT+ (clé CooSpo) : Polar H10, conseillée parce qu'elle envoie les vrais intervalles entre les battements, et Magene H303. En ANT+, si la clé reçoit peu de battements, mets le Wi-Fi sur un canal entre 1 et 5 (voir le guide).

## Versions portables (rien à installer)

- **Windows** : décompresse `Ryokan-1.3.0-windows.zip` (clic droit, « Extraire tout »), puis double-clic sur `Ryokan.bat`. S'il ne démarre pas, `Ryokan (con messaggi).bat` montre l'erreur.
- **Linux** : `chmod +x Ryokan-1.3.0-linux-x86_64.run`, puis `./Ryokan-1.3.0-linux-x86_64.run` : il s'extrait dans un dossier et se lance avec `Ryokan.sh`. Pour lire la carte il faut la permission sur le port série (en général le groupe `dialout`).
- **macOS** : décompresse le zip de ton processeur (`arm64` pour les Mac à puce Apple, `x86_64` pour les Mac Intel) et ouvre `Ryokan.app`. La première fois macOS peut le bloquer parce qu'il n'est pas signé : voir `LEGGIMI-macOS.txt`.

Les réglages sont dans `%APPDATA%\Ryokan` sous Windows et dans `~/.config/ryokan` sous Linux et macOS : une
nouvelle version les retrouve (la première fois elle reprend aussi ceux d'une version précédente) ; les données des parties dans
`Documents/Ryokan/dati`.

## Version en ligne de commande (Python 3.10 ou plus récent)

```
cd Ryokan
python -m pip install .        # installe les bibliothèques manquantes (BrainFlow reste à 5.23.0)
ryokan                         # ou : python -m ryokan
```

On peut aussi le lancer sans installer, depuis le dossier `Ryokan` : `python -m ryokan`.

## Signalements et contact

Les problèmes et les idées se signalent depuis le jeu (bouton « Signalements ») ou sur
<https://github.com/ryokan-game/ryokan/issues>. Le jeu prépare les informations techniques et n'envoie jamais de
lui-même les données des parties. Contact : ryokan@spaceof.info.

## Licence

© 2026 Davide Casciano. Le code est sous licence PolyForm Noncommercial 1.0.0 (`LICENSE.txt`) : on peut l'utiliser,
l'étudier, le modifier et le partager à des fins non commerciales. Textes, traductions, guides et graphismes
originaux sont sous CC BY-NC-SA 4.0 (`LICENSE-CC-BY-NC-SA-4.0.txt`). Un usage commercial demande l'autorisation de
l'auteur. Ressources et bibliothèques de tiers, avec leurs licences, dans `CREDITS_FR.md`.

Ryōkan est un jeu et un outil d'exploration personnelle, pas un dispositif médical, et il ne sert pas à apprendre à
méditer : il s'inspire des thèmes des pratiques de méditation orientales, mais les études EEG sur les différentes
pratiques méditatives sont encore en cours, et le neurofeedback appliqué à la méditation risque souvent de dévier
la pratique.
