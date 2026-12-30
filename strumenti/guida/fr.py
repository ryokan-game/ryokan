# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: CC-BY-NC-SA-4.0
"""Contenu du guide français (voir strumenti/guida_docx.py)."""

TITOLO = "Ryōkan"
SOTTOTITOLO = "Guide d'installation et d'utilisation, version 1.3.0"
PAGINA = "page"
RIGHE_FRONTESPIZIO = [
    "Jeux de calme et d'attention avec l'esprit et le cœur, dans le village du moine Ryōkan. Pour la carte EEG NeuroPawn Knight Board et une ceinture cardiaque de poitrine.",
    "Davide Casciano, décembre 2026. Code : PolyForm Noncommercial 1.0.0 ; textes et guide : CC BY-NC-SA 4.0.",
    "Fonctionne avec la NeuroPawn Knight Board : [neuropawn.tech](https://www.neuropawn.tech/) · communauté Discord : "
    "[discord.gg/Z4nXJreqXu](https://discord.gg/Z4nXJreqXu)",
]
FOTO_FRONTESPIZIO = "01_titolo.png"
INDICE_TITOLO = "Sommaire"
INDICE_AGGIORNA = "Clic droit ici puis « Mettre à jour les champs » pour afficher la table des matières."

BLOCCHI = [
    ("h1", "1. Ce qu'est Ryōkan"),
    ("p", "Ryōkan lit l'activité électrique du cerveau (l'**EEG**, électroencéphalogramme) avec la carte "
          "NeuroPawn Knight Board et la transforme en jeu. C'est du **neurofeedback** : tu vois et tu entends, "
          "moment par moment, une mesure de ton cerveau, et tu apprends par essais et erreurs à la déplacer dans "
          "la direction que le jeu récompense. Le jeu Souffle est en revanche du **biofeedback** : la même chose "
          "avec un signal du corps, le battement du cœur."),
    ("p", "Le nom vient de Ryōkan Taigu (1758-1831), moine zen et poète japonais qui, dans ses poèmes, raconte "
          "qu'il jouait à la balle avec les enfants du village. La balle est un **temari**, une balle brodée à la "
          "main, qui donne son nom au premier jeu. Il y a trois jeux :"),
    ("ul", [
        "**Temari (calme).** Entraîne un état de calme éveillé. La balle brodée se colore quand l'Alpha de la "
        "nuque grandit, une onde qui augmente d'habitude quand l'esprit s'apaise. Le temps en couleur brode "
        "une fleur sur la balle : les balles finies forment une collection.",
        "**Lanterne (concentration).** Entraîne la capacité à garder l'esprit sur une tâche. Une lanterne de "
        "papier reste immobile au centre : tant que l'esprit reste sur une petite tâche silencieuse, la flamme "
        "monte, et chaque passage de bonne lumière fait sonner une clochette.",
        "**Souffle.** Aide à se calmer avec la respiration. Une lune s'ouvre et se ferme au rythme de la "
        "respiration. Avec une ceinture cardiaque, le jeu récompense les respirations où le pouls monte et "
        "descend amplement et régulièrement avec le souffle, et cherche la respiration qui élargit le plus "
        "cette onde. Le casque n'est pas nécessaire.",
    ]),
    ("nota", "**Avertissement.** Ryōkan est un jeu et un outil d'exploration personnelle, pas un dispositif médical "
             ": il ne diagnostique ni ne soigne. Il s'inspire des thèmes des pratiques de méditation orientales, "
             "mais il n'enseigne pas à méditer : les études EEG sur les différentes pratiques méditatives sont "
             "encore en cours, et le neurofeedback appliqué à la méditation peut dévier la pratique. Il apprend à "
             "reconnaître et à retrouver un état ; les études ne montrent pas que des jeux comme celui-ci améliorent "
             "l'attention ou l'intelligence dans la vie de tous les jours (Melby-Lervåg et al., 2016 ; Simons et "
             "al., 2016)."),
    ("h2", "Mots qui reviennent souvent"),
    ("tab", [
        "Mot",
        "Ce qu'il veut dire, en mots simples",
    ], [
        [
            "Alpha",
            "Onde du cerveau d'environ 8 à 12 oscillations par seconde (hertz, Hz). Elle est d'habitude plus forte "
            "sur la nuque quand on est détendu et que le regard est doux ; elle baisse quand l'attention se tourne "
            "vers l'extérieur.",
        ],
        [
            "Thêta",
            "Onde plus lente, 4-8 Hz. Sur le front, au centre, elle monte avec l'effort mental ; sur toute la tête, "
            "surtout à l'arrière, elle monte avec la somnolence et avec l'esprit qui vagabonde.",
        ],
        [
            "Bêta",
            "Ondes plus rapides, ici 13-22 Hz, liées à l'activité et à l'effort mental.",
        ],
        [
            "Indice d'engagement",
            "Le rapport entre la Bêta et la somme de l'Alpha et de la Thêta au centre de la tête (Cz et Fz). "
            "Dans les études, il monte quand l'esprit travaille sur une tâche ; le jeu ne fait que "
            "l'enregistrer (chapitre 8).",
        ],
        [
            "µV (microvolt)",
            "Millionièmes de volt : l'unité avec laquelle on mesure le signal des électrodes.",
        ],
        [
            "Seuil",
            "La valeur que la mesure doit dépasser pour avoir la récompense. Le jeu la choisit à partir de ton "
            "repos et la monte un peu à chaque manche (chapitre 6).",
        ],
        [
            "Artefact ou perturbation",
            "Signal qui ne vient pas du cerveau : clignements, mâchoire, mouvements de la tête, une électrode qui "
            "se détache. Dans les passages perturbés il n'y a pas de récompense.",
        ],
        [
            "Calibration du jour",
            "Quelques gestes guidés (cligner, avaler…) avec lesquels le jeu apprend à quoi ressemblent aujourd'hui "
            "les perturbations dans ton signal.",
        ],
        [
            "Manche",
            "Un passage de jeu de quelques minutes. Une partie a d'habitude 3 manches, avec une pause entre l'une "
            "et l'autre.",
        ],
        [
            "Bourdonnement du secteur",
            "La perturbation du courant électrique de la maison, à 50 Hz en Europe et à 60 Hz en Amérique du Nord. "
            "S'il grandit sur une électrode, ce contact se dégrade.",
        ],
        [
            "Onde du pouls",
            "De combien le pouls monte quand on inspire et descend quand on expire, en battements par minute (par "
            "exemple de 60 à 70 et retour : onde 10). Expliquée au chapitre 7, Souffle.",
        ],
        [
            "HRV",
            "Variabilité du pouls : de combien le temps entre un battement et le suivant change.",
        ],
        [
            "Pic Alpha",
            "La fréquence à laquelle ton Alpha est la plus forte, d'habitude entre 8 et 12 Hz. Le jeu "
            "construit les bandes autour de ce pic.",
        ],
        [
            "Écart-type, z",
            "L'écart-type dit de combien les valeurs du repos s'éloignent d'habitude de la moyenne ; z dit de "
            "combien d'écarts-types une valeur se trouve au-dessus ou en dessous de la moyenne du repos.",
        ],
        [
            "Quantile",
            "La valeur sous laquelle tombe une certaine part des moments du repos : le quantile 0,70 est plus "
            "haut que 70 % de ces moments.",
        ],
        [
            "RSA",
            "Arythmie sinusale respiratoire : le pouls qui monte à l'inspiration et descend à l'expiration. "
            "C'est l'onde du pouls.",
        ],
        [
            "Résonance",
            "Le rythme de respiration, chez les adultes d'habitude entre 4,5 et 6,5 par minute, auquel l'onde "
            "du pouls devient plus ample.",
        ],
        [
            "RMSSD",
            "Mesure de la variabilité entre un battement et le suivant, en millisecondes, liée à l'action du "
            "nerf vague. Elle ne se calcule qu'avec les ceintures qui envoient les vrais intervalles.",
        ],
    ], [4.0, 12.6]),
    ("h1", "2. Ce qu'il faut"),
    ("h2", "Ordinateur"),
    ("ul", [
        "**Système** : Windows 10 ou 11 64 bits, Linux 64 bits (x86_64) ou macOS (puce Apple ou Intel). Pour "
        "chacun il existe une version portable, qui n'oblige à rien installer (chapitre 3) ; les versions pour "
        "Windows et Linux ont été essayées, celle pour macOS non. Avec Python 3.10 ou plus récent, le jeu se "
        "lance aussi depuis la ligne de commande (chapitre 4).",
        "**Ports** : un port USB pour la carte (le câble fourni est USB-C aux deux bouts ; pour un port USB-A "
        "il faut un adaptateur ou un câble adapté, à condition qu'il transmette les données et pas seulement le "
        "courant). Pour la ceinture cardiaque : le Bluetooth 4.0 ou plus récent (Bluetooth Low Energy), que "
        "presque tous les portables récents ont, ou bien un deuxième port USB pour une clé ANT+.",
        "**Écran** : à partir de 800×600 ; la taille de référence est 1366×768, et le jeu a été essayé jusqu'en "
        "4K.",
        "**Sécurité** : selon la documentation NeuroPawn, la carte ne doit pas être reliée à des appareils "
        "branchés sur le secteur pendant que les électrodes sont sur la tête. Avec un portable : débrancher le "
        "chargeur pendant le jeu.",
    ]),
    ("h2", "Carte et casque NeuroPawn"),
    ("p", "Sources : documentation officielle (docs.neuropawn.tech) et site du fabricant (neuropawn.tech)."),
    ("ul", [
        "**Carte NeuroPawn Knight Board, variante IMU** : 8 canaux EEG et un capteur de mouvement à 9 axes "
        "(accéléromètre, gyroscope, magnétomètre) sur la carte. Le jeu utilise l'accéléromètre et le gyroscope "
        "pour reconnaître les mouvements de la tête. La Knight Board sans IMU n'est pas prise en charge. Sur le "
        "site, la variante IMU est vendue comme un produit à part : qui achète le kit doit vérifier qu'il a "
        "bien celle-là.",
        "**Casque rigide NeuroPawn**, construit sur le système 10-10, en trois tailles selon le tour de tête : "
        "petite 48-52 cm, moyenne 52-58, grande 58-64. Il est rigide, donc les positions restent les mêmes "
        "d'une fois à l'autre.",
        "**Électrodes** : jusqu'à 8. Le kit « Biopotential » contient 8 électrodes sèches à pointes (elles "
        "traversent les cheveux et s'utilisent à sec), 4 électrodes « confort » qui n'enregistrent pas et "
        "servent à équilibrer le casque (aux positions C5, F5, C6 et F6), de la pâte conductrice, une pince "
        "pour le lobe de l'oreille et le câble USB-C. On peut aussi utiliser les pointes avec une goutte de "
        "gel, ou les cupules en or (vendues à part) avec de la pâte ou du gel ; il faut ensuite nettoyer les "
        "électrodes, car le gel séché abîme le revêtement.",
        "**Pince au lobe** : c'est la référence commune (entrée COMM de la carte). Dans le jeu, on indique sur "
        "quelle oreille elle est placée.",
    ]),
    ("foto2", [
        ("casco_1.jpg", "Le casque monté, vu d'en haut : la carte au-dessus de la tête, les fils vers les électrodes, la sangle "
         "sous le menton et la pince pour le lobe."),
        ("casco_3.jpg", "La carte fixée sur le casque, avec les fils colorés qui descendent vers les électrodes."),
    ]),
    ("foto2", [
        ("casco_4.jpg", "Le casque vu de côté : les pointes des électrodes dépassent à l'intérieur de la coque."),
        ("casco_2.jpg", "Le casque avec la sangle sous le menton ; à droite, les fils qui vont à la carte."),
    ]),
    ("h2", "Les positions du casque"),
    ("tab", [
        "Canal de la carte",
        "Position",
        "À quoi elle sert",
    ], [
        [
            "1, 2, 3",
            "O1, O2, Pz (nuque)",
            "L'Alpha qui colore la balle ; dans la Lanterne, l'Alpha qui doit baisser et la Thêta de "
            "comparaison",
        ],
        [
            "5, 8",
            "Fz, FCz (front, au centre)",
            "La Thêta du front, l'une des deux parties de l'indice de la Lanterne",
        ],
        [
            "4",
            "Cz (centre de la tête)",
            "Muscles tendus ; enregistre l'indice d'engagement, qui n'entre pas dans la récompense",
        ],
        [
            "6, 7",
            "AF7, AF8 (au-dessus des yeux)",
            "Sentinelles des clignements et des mouvements des yeux",
        ],
        [
            "-",
            "C5, F5, C6, F6",
            "Électrodes « confort » : elles tiennent le casque et n'enregistrent pas",
        ],
    ], [3.6, 5.0, 8.0]),
    ("img", "04_casco.png", "L'écran « Le casque » : en rouge les positions de la nuque qui colorent la balle, en gris clair les "
            "coussinets confort."),
    ("h2", "Quelles électrodes il faut et pourquoi"),
    ("p", "Pendant le jeu, toutes les électrodes montées sont enregistrées et sauvegardées, même si elles n'ont "
          "pas le même poids. Dans le Temari, la récompense vient de la nuque ; dans la Lanterne, de la nuque, où "
          "l'Alpha doit baisser, et du front (Fz, FCz) comparé à la nuque. Les autres canaux servent à "
          "reconnaître les perturbations, aux rapports et aux recherches que tu voudrais peut-être mener plus "
          "tard sur tes données. Le Souffle n'utilise aucune électrode."),
    ("tab", [
        "Électrode",
        "Pendant le jeu",
        "Si elle n'est pas montée",
    ], [
        [
            "O1, O2, Pz (nuque)",
            "Indispensables dans les deux jeux EEG. Dans le Temari, leur Alpha colore la balle et le rapport "
            "Thêta/Alpha signale la somnolence ; dans la Lanterne, leur Alpha est l'une des deux parties de "
            "l'indice, et leur Thêta est le terme de comparaison du front et le frein pour la somnolence.",
            "On ne peut pas les retirer.",
        ],
        [
            "Fz, FCz (front, au centre)",
            "Indispensables dans la Lanterne : elles donnent la Thêta frontale, l'une des deux parties de l'indice, "
            "et leur bourdonnement du secteur contrôle le contact. Dans le Temari, elles ne comptent que pour les "
            "muscles tendus.",
            "On ne peut pas les retirer.",
        ],
        [
            "Cz (centre)",
            "Reconnaît les muscles tendus ; enregistre l'indice d'engagement, qui n'entre pas dans la récompense.",
            "On peut la retirer.",
        ],
        [
            "AF7, AF8 (au-dessus des yeux)",
            "Dans la Lanterne, elles servent de sentinelles des clignements : au-dessus des yeux, un clignement est "
            "beaucoup plus grand que sur Fz et FCz, où il pourrait passer inaperçu et salir la Thêta. Elles "
            "reconnaissent aussi les muscles du front.",
            "On peut les retirer : les jeux fonctionnent, mais dans la Lanterne les petits clignements peuvent "
            "passer inaperçus.",
        ],
        [
            "Gyroscope et accéléromètre de la carte",
            "Ils arrêtent la récompense si la tête bouge ou si la posture change.",
            "Ils sont dans la carte : ils restent toujours actifs.",
        ],
        [
            "Ceinture cardiaque",
            "Seulement dans le jeu Souffle, où le casque n'est pas nécessaire.",
            "Le Souffle se fait avec la lune seule, sans écoute et sans récompense.",
        ],
    ], [3.6, 8.2, 4.8]),
    ("p", "Les électrodes qui ne sont pas montées se signalent dans l'écran « Le casque » avec un clic de plus "
          "sur le type d'électrode : après « sèche », « gel » et « cupule en or » vient « non monté », dessiné "
          "avec un cercle en pointillé. On ne peut le faire que pour Cz, AF7 et AF8, car aucun jeu ne dépend "
          "d'elles seules. Un canal non monté n'est pas allumé sur la carte et n'entre pas dans les mesures ; son "
          "interrupteur sur la carte doit être tourné vers les broches. La calibration du jour ne vaut qu'avec "
          "les mêmes électrodes : si tu en retires une, le jeu demande une nouvelle calibration."),
    ("img", "04b_casco_lanterna_af8_tolto.png", "« Le casque » pour la Lanterne, avec AF8 marquée comme non montée (cercle en pointillé). En rouge, les "
            "positions qui allument la lanterne."),
    ("h2", "Ceinture cardiaque"),
    ("p", "Elle sert au biofeedback du Souffle. Sans ceinture, on peut quand même faire le Souffle : la lune "
          "guide la respiration de la même façon, mais sans écoute du pouls et sans récompense. Le jeu lit deux "
          "types de ceinture."),
    ("ul", [
        "**Bluetooth** : toute ceinture thoracique ou tout capteur qui transmet le pouls avec le service "
        "standard Bluetooth « Heart Rate » (Bluetooth Low Energy). Le jeu se connecte tout seul à la première "
        "qu'il trouve ; les autres applis ou les téléphones connectés à la ceinture doivent d'abord être "
        "déconnectés.",
        "**ANT+** : les ceintures qui transmettent en ANT+, le système radio utilisé par beaucoup d'appareils "
        "de sport, à travers une clé USB ANT+ (Garmin USB-m, Garmin USB2, CooSpo, CYCPLUS, Anself et "
        "similaires). Avec une clé qui reçoit bien, il arrive environ quatre messages par seconde. Les vrais "
        "intervalles entre un battement et le suivant dépendent de la ceinture, pas de la connexion : les "
        "ceintures qui les mesurent les envoient aussi bien en ANT+ qu'en Bluetooth. La prise en charge ANT+ a "
        "été essayée avec une clé CooSpo (ANT USBStick2) et deux ceintures, la Magene H303 et la Polar H10. La "
        "clé doit être préparée une seule fois (voir plus bas).",
    ]),
    ("tab", [
        "Ceinture ou capteur",
        "Connexion",
        "État",
        "Notes",
    ], [
        [
            "Magene H303",
            "Bluetooth et ANT+",
            "Essayée en Bluetooth et en ANT+",
            "Elle envoie le pouls par minute environ deux fois par seconde et en tire les intervalles entre les "
            "battements, dans les deux connexions : l'onde du pouls apparaît bien plus petite qu'en réalité (voir "
            "plus bas).",
        ],
        [
            "Polar H10",
            "Bluetooth et ANT+",
            "Essayée en Bluetooth et en ANT+",
            "Elle envoie les vrais intervalles entre les battements, dans les deux connexions. C'est la ceinture "
            "conseillée.",
        ],
        [
            "Polar H9, H7",
            "Bluetooth (H9 aussi ANT+)",
            "Devraient fonctionner, non essayées",
            "",
        ],
        [
            "Garmin HRM-Dual, HRM-Pro",
            "Bluetooth et ANT+",
            "Devraient fonctionner, non essayées",
            "",
        ],
        [
            "Wahoo TICKR, Coospo H6 et H808S",
            "Bluetooth et ANT+",
            "Devraient fonctionner, non essayées",
            "",
        ],
        [
            "Brassards optiques (Polar Verity Sense, Coospo HW807)",
            "Bluetooth",
            "Devraient fonctionner, non essayés",
            "Ils mesurent le pouls avec la lumière : un peu moins précis pour l'onde du pouls.",
        ],
    ], [4.3, 3.6, 3.4, 5.3]),
    ("p", "« Devraient fonctionner » est une déduction : ces ceintures déclarent le même service standard que "
          "celui que le jeu lit, mais elles n'ont pas été essayées avec Ryōkan. Les montres ne sont pas dans la "
          "liste : même quand elles transmettent le pouls, elles le mesurent avec la lumière au poignet et le "
          "mettent à jour lentement, et l'onde du pouls, qui change à chaque respiration, se perd. Pour ce jeu, "
          "une ceinture thoracique donne de meilleurs résultats."),
    ("p", "**Magene H303 et Polar H10 comparées.** Avec la même personne et la même respiration guidée à 6 "
          "respirations par minute, l'onde du pouls mesurée par le jeu était de 17 à 28 battements avec la Polar "
          "H10 et de 3 à 7 avec la Magene. La Magene envoie un pouls par minute qui est une moyenne de plusieurs "
          "battements, et la moyenne aplatit l'onde. La variabilité battement par battement (RMSSD) était de 40 à "
          "53 millisecondes avec la H10 et de 14 avec la Magene, une valeur fausse car calculée sur des "
          "intervalles tirés du pouls par minute : avec la Magene la moitié des intervalles était égale au "
          "précédent, avec la H10 1 %. Avec la Magene le jeu fonctionne, mais il récompense une onde plus petite "
          "et moins précise. Avec la H10, Bluetooth et ANT+ se valent : en six séances les intervalles reçus "
          "couvraient tout le temps, sans battement perdu."),
    ("p", "**Préparer la clé ANT+** (une seule fois). Sous Windows, la clé doit utiliser le pilote WinUSB : "
          "télécharge le programme Zadig sur [zadig.akeo.ie](https://zadig.akeo.ie/), insère la clé, dans Zadig "
          "choisis *Options* → *List All Devices*, sélectionne « ANT USBStick2 » (ou « ANT USB-m Stick »), "
          "choisis le pilote WinUSB et appuie sur *Install Driver* (ou *Replace Driver*, si la clé avait déjà un "
          "pilote). Après cette étape, Garmin Express ne voit plus la clé ; on revient en arrière en "
          "désinstallant le périphérique dans le Gestionnaire de périphériques. Sous Linux, il faut la permission "
          "d'utiliser la clé : on ajoute une règle udev avec la commande ci-dessous et on réinsère la clé. Sous "
          "macOS, aucune préparation n'est nécessaire."),
    ("nota", "echo 'SUBSYSTEM==\"usb\", ATTRS{idVendor}==\"0fcf\", ATTRS{idProduct}==\"1008\", MODE=\"0666\"' | sudo "
             "tee /etc/udev/rules.d/ant-usb.rules  (pour la clé USB-m, le code produit est 1009)"),
    ("p", "**Si la clé reçoit peu de battements.** ANT+ émet à faible puissance et toujours sur la même "
          "fréquence, 2457 MHz, qui se trouve dans les canaux 10, 11 et 12 du Wi-Fi à 2,4 GHz. Si le routeur "
          "utilise l'un de ces canaux, la clé perd la plupart des messages : lors d'un essai, avec le Wi-Fi sur "
          "le canal 11, il en arrivait 15 % ; sur le canal 5, 98 %. Sous Windows, le canal se voit dans les "
          "propriétés du réseau Wi-Fi ; on le change dans les réglages du routeur, en choisissant un canal entre "
          "1 et 5. Sinon on utilise le réseau à 5 GHz, si le routeur en a un, ou on coupe le Wi-Fi pendant qu'on "
          "joue : le jeu n'a pas besoin d'Internet. Il aide aussi de garder la clé près de la ceinture, par "
          "exemple avec une rallonge USB. Quand il arrive moins d'un battement par seconde, le Souffle le signale "
          "par un avis."),
    ("h1", "3. Installation : versions portables"),
    ("p", "C'est le chemin le plus simple : tout est déjà dans le paquet, Python compris. On n'installe rien et "
          "on ne touche pas au reste de l'ordinateur. Les données des parties vont dans "
          "**Documents\\Ryokan\\dati** (le dossier est créé à la première partie) ; on peut choisir un autre "
          "dossier dans les Réglages."),
    ("h2", "Windows"),
    ("ol", [
        "Copie **Ryokan-1.3.0-windows.zip** où tu veux, par exemple dans Documents.",
        "Clic droit sur le fichier → **Extraire tout…** → Extraire. Le dossier Ryokan-1.3.0-windows apparaît "
        "(quelques milliers de fichiers : cela prend quelques minutes). Ne lance pas le jeu en ouvrant le zip "
        "d'un double clic et en cliquant à l'intérieur : Windows le démarrerait depuis un dossier temporaire, "
        "sans les autres parties.",
        "Ouvre le dossier et double-clique sur **Ryokan.bat**. La première fois, Windows peut afficher "
        "l'avertissement « Windows a protégé votre ordinateur » : clic sur *Informations complémentaires* → "
        "*Exécuter quand même*.",
        "Si la fenêtre n'apparaît pas, lance **Ryokan (con messaggi).bat** : une fenêtre noire affiche "
        "l'erreur. Les erreurs sont aussi écrites dans %APPDATA%\\Ryokan\\errori.log.",
    ]),
    ("h2", "Linux (x86_64)"),
    ("ol", [
        "Copie **Ryokan-1.3.0-linux-x86_64.run** dans ton dossier personnel.",
        "Dans un terminal : *sh Ryokan-1.3.0-linux-x86_64.run*. Le paquet s'extrait dans ~/Ryokan-1.3.0 et "
        "lance le jeu. Avec *--cartella DOSSIER* on choisit un autre dossier, avec *--solo-estrai* on l'extrait "
        "sans le lancer.",
        "Les fois suivantes, on le lance avec **~/Ryokan-1.3.0/Ryokan.sh**.",
        "Pour lire la carte, il faut la permission sur le port série : d'habitude il suffit de s'ajouter au "
        "groupe dialout (*sudo usermod -aG dialout $USER*, puis se déconnecter et se reconnecter). Le port de "
        "la carte s'appelle d'habitude /dev/ttyUSB0.",
    ]),
    ("h2", "macOS"),
    ("ol", [
        "Choisis le zip de ton processeur : **Ryokan-1.3.0-macos-arm64.zip** pour les Mac à puce Apple (M1 et "
        "suivants), **Ryokan-1.3.0-macos-x86_64.zip** pour les Mac à processeur Intel. Décompresse-le d'un "
        "double clic.",
        "Ryōkan n'est pas signé par un développeur enregistré auprès d'Apple, donc macOS le bloque la première "
        "fois. Fais un clic droit sur **Ryokan.app** → *Ouvrir*, puis de nouveau *Ouvrir*. Sur macOS 15 et "
        "suivants : essaie de l'ouvrir, ferme l'avertissement, puis dans *Réglages Système* → *Confidentialité "
        "et sécurité* appuie sur *Ouvrir quand même*.",
        "Si macOS dit que l'application est endommagée, ouvre le Terminal et écris *xattr -dr "
        "com.apple.quarantine* suivi du chemin du dossier (on peut faire glisser le dossier dans la fenêtre du "
        "Terminal). La commande enlève la marque « téléchargé depuis Internet ».",
        "À la première connexion de la ceinture, macOS demande la permission d'utiliser le Bluetooth : il faut "
        "l'accorder. Si l'application ne démarre pas, **Ryokan.command** ouvre le Terminal et affiche les "
        "messages. Les instructions sont aussi dans le fichier LEGGIMI-macOS.txt.",
    ]),
    ("h2", "Ce qu'il y a dans le dossier"),
    ("tab", [
        "Dans le dossier",
        "Ce que c'est",
    ], [
        [
            "Ryokan.bat, Ryokan.sh, Ryokan.app",
            "Lance le jeu (Windows, Linux, macOS)",
        ],
        [
            "Ryokan (con messaggi).bat, Ryokan.command",
            "Lance le jeu en affichant les éventuelles erreurs",
        ],
        [
            "python",
            "Python 3.13 autonome avec les bibliothèques (BrainFlow, pygame-ce, NumPy, Matplotlib, Bleak, pySerial, "
            "openant, pyusb)",
        ],
        [
            "ryokan",
            "Le jeu : code, textes dans les quatre langues, images, sons, polices",
        ],
        [
            "Guida_Ryokan_IT.pdf et traductions",
            "Ce guide en italien, anglais, français et espagnol",
        ],
        [
            "LEGGIMI.md, README.md, LISEZMOI.md, LEAME.md",
            "Instructions courtes dans les quatre langues",
        ],
        [
            "LICENSE.txt, LICENSE-CC-BY-NC-SA-4.0.txt, CREDITS_FR.md",
            "Licences et crédits des images, sons, polices, bibliothèques",
        ],
    ], [6.4, 10.2]),
    ("p", "Pour passer à une nouvelle version, il suffit de la décompresser et de la lancer. Les réglages sont dans "
          "%APPDATA%\\Ryokan sous Windows et dans ~/.config/ryokan sous Linux et macOS, les données des parties dans "
          "Documents\\Ryokan\\dati : la nouvelle version les retrouve, et la première fois elle reprend aussi les "
          "réglages d'une version précédente qui les gardait à côté du programme. Les nouvelles options partent de la "
          "valeur conseillée, et les choix que tu avais changés restent."),
    ("h1", "4. Installation : version en ligne de commande"),
    ("p", "Pour qui utilise déjà Python. Il faut Python 3.10 ou plus récent."),
    ("ol", [
        "Copie le dossier Ryokan (celui avec pyproject.toml) où tu veux.",
        "Ouvre un terminal (sous Windows, l'Invite de commandes ou PowerShell) et entre dans le dossier, par "
        "exemple *cd Documents/Ryokan*.",
        "Installe avec *python -m pip install .* : seules les bibliothèques qui manquent sont installées.",
        "Lance avec *ryokan* ou *python -m ryokan*.",
    ]),
    ("p", "On peut aussi jouer sans installer : depuis le dossier Ryokan, il suffit de *python -m ryokan*, si les "
          "bibliothèques sont déjà là. Avec *python -m ryokan --versione* on voit la version. Comme dans les versions "
          "portables, les réglages sont dans %APPDATA%\\Ryokan sous Windows et dans ~/.config/ryokan sous Linux et macOS ; "
          "la variable d'environnement RYOKAN_CONFIG permet d'indiquer un autre dossier."),
    ("h1", "5. Premier lancement"),
    ("h2", "Langue"),
    ("p", "En haut à droite de l'écran d'accueil : IT, EN, FR, ES (italien, anglais, français, espagnol). Au "
          "premier lancement, le jeu est en anglais ; la langue choisie reste enregistrée."),
    ("h2", "Fenêtre, plein écran et résolution"),
    ("p", "Le jeu s'ouvre dans une fenêtre qui remplit presque tout l'écran ; on peut l'agrandir ou la rétrécir "
          "avec la souris. F11, ou l'option « Plein écran (F11) » dans les Réglages, passe en plein écran et "
          "revient en arrière, à tout moment : une mesure en cours continue."),
    ("p", "Le dessin de référence est celui d'un portable 1366×768. Sur d'autres écrans, tout est agrandi ou "
          "réduit en proportion, sans rien couper, de 800×600 à la 4K. Sur les petits écrans, le texte est plus "
          "petit ; sur les grands, agrandi, il est un peu moins net qu'à sa taille réelle."),
    ("h2", "Réglages"),
    ("img", "02_impostazioni.png", "Les réglages, avec le mode développeur activé."),
    ("tab", [
        "Option",
        "Ce qu'elle fait",
        "Valeur initiale",
    ], [
        [
            "Langue",
            "Italien, anglais, français, espagnol.",
            "anglais",
        ],
        [
            "Port de la carte",
            "Le port série de la Knight Board. À côté apparaissent les ports trouvés : un clic les choisit.",
            "COM5 (Windows), /dev/ttyUSB0",
        ],
        [
            "Dossier des données",
            "Où vont les parties, les calibrations et les progrès.",
            "Documents\\Ryokan\\dati",
        ],
        [
            "Manches par partie, minutes par manche",
            "Durée de la partie. On les change aussi sur l'écran qui précède la partie.",
            "3 de 2 minutes",
        ],
        [
            "Repos initial",
            "Secondes de repos les yeux ouverts au début : elles servent à choisir le seuil.",
            "60 s",
        ],
        [
            "Souffle (durée)",
            "Minutes de respiration guidée. On la change aussi sur l'écran du Souffle.",
            "10",
        ],
        [
            "Tâche mentale",
            "La tâche suggérée dans la Lanterne : des mots qui commencent par une lettre, des choses d'une "
            "catégorie (animaux, villes, métiers…) ou compter à rebours de 3 en 3. À chaque manche, et chaque "
            "minute pendant la manche, le jeu propose une nouvelle lettre, une nouvelle catégorie ou un nouveau "
            "nombre de départ.",
            "des mots avec une lettre",
        ],
        [
            "Niveau",
            "Facile, Normal ou Difficile : de combien tu dois faire mieux que ton repos pour avoir la récompense "
            "(chapitre 6, « Comment le jeu décide la récompense »).",
            "Normal",
        ],
        [
            "Secteur 50 Hz / 60 Hz",
            "La fréquence du courant électrique de ton pays : 50 Hz en Europe, en Afrique et dans une grande partie "
            "de l'Asie, 60 Hz en Amérique du Nord, dans une partie de l'Amérique du Sud et du Japon. Le contrôle du "
            "contact et le jeu mesurent le bourdonnement à cette fréquence ; si le contrôle du contact voit le "
            "bourdonnement de l'autre, il le dit.",
            "50 Hz",
        ],
        [
            "Musique dans les menus",
            "Musique lente (cithare guzheng et flûte xiao, composée et synthétisée par le programme) dans les "
            "écrans avant le jeu. Elle s'éteint toute seule pendant le contrôle du contact, la calibration et les "
            "jeux.",
            "oui",
        ],
        [
            "Volume, sons d'ambiance, sons de la respiration",
            "L'ambiance est basse (clochettes ou étang selon la saison ; aucune en hiver, car dans les jeux le vent "
            "est un signal) pour ne pas perturber la mesure.",
            "7, oui, oui",
        ],
        [
            "Mode développeur",
            "Affiche le rejeu d'enregistrements, le test des tâches et le test d'honnêteté (chapitre 11).",
            "non",
        ],
        [
            "Plein écran",
            "Jeu en plein écran.",
            "non",
        ],
    ], [4.0, 9.6, 3.0]),
    ("h2", "Qui joue"),
    ("p", "Chaque personne a ses propres données, ses propres calibrations et ses propres progrès (balles "
          "brodées, clochettes, minutes de respiration, meilleure respiration). Choisis un nom dans la liste ou "
          "écris-en un nouveau et appuie sur Créer."),
    ("h1", "6. Le déroulement d'une partie"),
    ("p", "Après Jouer, on choisit le jeu et d'où vient le signal : avec le casque NeuroPawn, ou « Essayer sans "
          "casque » (signal simulé, chapitre 11). Pour le Souffle, on choisit entre « Avec le casque », qui "
          "enregistre aussi l'EEG, mais seulement pour le regarder ensuite, et « Sans casque (ceinture seule) ». "
          "Du casque à la calibration, les quatre étapes de la préparation (Casque, Connexion, Contact, "
          "Calibration) sont indiquées en haut à droite, celle en cours mise en évidence."),
    ("img", "03_modalita.png", "Le choix du jeu et de la source du signal."),
    ("h2", "1 · Le casque"),
    ("p", "Le schéma de la tête montre les positions. Pour chacune, on indique le type d'électrode (sèche, gel, "
          "cupule en or, et pour Cz, AF7 et AF8 aussi « non monté » : un clic change) et de quel côté est la "
          "pince à l'oreille. Les choix restent enregistrés. Si tu changes de type d'électrode par rapport à la "
          "dernière fois, le jeu conseille la calibration complète."),
    ("h2", "2 · Connexion"),
    ("p", "Le jeu ouvre le port, fait jusqu'à trois essais et allume les canaux un par un. Cela prend environ 20 "
          "secondes."),
    ("h2", "3 · Contrôle du contact"),
    ("p", "Avant de commencer, il vaut mieux vérifier que chaque fil est dans la bonne entrée de la carte et "
          "enfoncé jusqu'au bout : un fil dans la mauvaise entrée ou inséré à moitié donne du bourdonnement sur "
          "beaucoup d'électrodes à la fois."),
    ("p", "Dix secondes immobile, les yeux ouverts. Puis le premier bip sonne, avec l'inscription « Serre les "
          "dents maintenant » et un compte à rebours : on serre tout de suite les dents et on les garde serrées "
          "jusqu'au deuxième bip, trois secondes plus tard. À la fin, une carte de la tête marque chaque "
          "électrode : un cercle vert avec ✓ si elle est en place, un anneau rouge avec ✗ s'il faut l'arranger. À "
          "côté, pour chaque électrode à arranger, le jeu dit ce qui ne va pas et ce qu'il faut faire. Le bouton "
          "« Détails » affiche les chiffres."),
    ("img", "05_contatto.png", "Le contrôle du contact : en vert les électrodes en place, en rouge celles à arranger, avec ce qu'il "
            "faut faire."),
    ("p", "Pendant les dix secondes d'immobilité, l'écran ne montre qu'un point et un anneau qui se ferme "
          "lentement, pour qu'il n'y ait rien à lire. Dans le résultat, seules comptent les électrodes dont le "
          "jeu choisi a besoin : pour le Temari O1, O2 et Pz, pour la Lanterne aussi Fz et FCz. Une autre "
          "électrode à arranger est marquée d'un anneau doré, avec une note disant que ce jeu n'en a pas besoin, "
          "et n'empêche pas de jouer."),
    ("tab", [
        "Contrôle",
        "Bon si",
        "Si ça ne va pas",
    ], [
        [
            "Signal (amplitude au repos)",
            "sous 60 µV (150 µV pour AF7 et AF8, qui voient les clignements)",
            "« trop agité » : contact qui bouge ou insuffisant",
        ],
        [
            "Bourdonnement du secteur (50 ou 60 Hz)",
            "sous 35 µV",
            "« bourdonnement électrique » : contact faible, câble près d'une prise. S'il est élevé sur presque "
            "toutes les électrodes à la fois, la cause est commune : ordinateur branché sur le secteur, pince qui "
            "touche à peine le lobe, fils mal insérés",
        ],
        [
            "Réaction aux dents serrées",
            "le signal des muscles grandit d'au moins 3 fois (1,5 fois pour O1 et O2, loin de la mâchoire)",
            "« ne sent pas les dents » : l'électrode ne touche pas la peau",
        ],
        [
            "Saturation",
            "jamais à la limite de la carte",
            "« saturé » : l'électrode ne touche pas",
        ],
        [
            "Canaux tous identiques",
            "les canaux sont différents entre eux",
            "pince d'oreille ou référence détachées",
        ],
    ], [4.2, 5.6, 6.8]),
    ("p", "On peut refaire le contrôle ou continuer quand même : les passages perturbés ne sont pas récompensés. "
          "Chaque contrôle enregistre le signal brut et les résultats dans le dossier des données, dans « "
          "ryokan-contatto » : ainsi, un contrôle douteux peut être revu ensuite."),
    ("h2", "4 · Calibration du jour"),
    ("p", "Quelques gestes guidés par les bips. Le jeu mesure de combien chaque geste fait monter le signal par "
          "rapport au repos et utilise la moitié de la réponse comme seuil de la perturbation, dans des limites "
          "sûres."),
    ("tab", [
        "Version",
        "Gestes",
        "Quand elle convient",
    ], [
        [
            "Courte (environ 1 minute)",
            "repos, clignements, déglutition (et dents serrées si le contrôle du contact ne les a pas mesurées)",
            "d'habitude : les autres seuils viennent de la dernière complète",
        ],
        [
            "Complète (environ 3 minutes)",
            "repos, clignements, dents, front, déglutition, tête tournée, tête en avant, repos final",
            "la première fois, si la dernière complète a plus de 14 jours, si les électrodes ont changé",
        ],
        [
            "Utiliser celle du jour",
            "aucun",
            "si tu as déjà fait aujourd'hui une calibration avec les mêmes électrodes et que tu n'as pas retiré le "
            "casque",
        ],
    ], [4.0, 7.0, 5.6]),
    ("p", "La calibration se vérifie toute seule, sans qu'il faille lire des chiffres. Chaque étape est jugée dès "
          "qu'elle se termine :"),
    ("ul", [
        "**le calme** est bon si au plus un quart des secondes a des perturbations de muscles, de tête qui "
        "bouge ou d'ondes lentes sur les électrodes éloignées des yeux (les clignements spontanés ne comptent "
        "pas : les yeux ouverts, ils sont normaux) ;",
        "**un geste** est « bien visible » s'il fait monter le signal assez pour qu'on puisse en étalonner le "
        "seuil et si au moins la moitié des répétitions sont reconnues ; « peu visible » si on n'en reconnaît "
        "que quelques-unes ; « presque invisible » si on n'en reconnaît aucune.",
    ]),
    ("p", "Si une étape ne va pas, l'écran dit pourquoi et comment mieux la refaire (par exemple « cligne dès le "
          "bip, en fermant bien les yeux »), et on choisit entre la refaire (touche R) ou continuer (ESPACE). "
          "Chaque étape peut être tentée au plus trois fois. Les essais écartés restent dans le fichier brut, "
          "signalés par le marqueur 98, mais n'entrent pas dans le calcul. Si un geste ne se voit pas, le jeu "
          "utilise pour cette perturbation les valeurs de départ, qui conviennent presque toujours ; si le calme "
          "reste agité, aucun seuil n'est étalonné, car avec une référence agitée les seuils seraient trop "
          "sensibles."),
    ("img", "06_taratura_esito.png", "Une étape à refaire : ce qui ne va pas, comment la refaire, et le choix entre refaire et continuer."),
    ("p", "À la fin, un résumé avec ✓ (bien), ! (à noter) et ✗ (pas réussi) dit si on peut jouer, ce que le jeu "
          "fera de chaque perturbation et quelles électrodes vérifier. Les gestes bien reconnus tiennent sur une "
          "seule ligne. Un geste peut aussi être bien visible mais beaucoup plus faible, ou plus fort, que dans "
          "les calibrations précédentes : sa ligne le dit avec un « ! ». La calibration est valable quand même ; "
          "un geste plus faible que d'habitude veut souvent dire qu'une électrode touche moins bien que "
          "d'habitude, et il vaut mieux la vérifier. S'il vaut mieux refaire la calibration, le bouton « Refaire "
          "la calibration » apparaît."),
    ("img", "07_taratura_riassunto.png", "Le résumé de la calibration : ici la déglutition ne s'est pas vue et le jeu utilise pour cette "
            "perturbation les valeurs de départ."),
    ("h2", "5 · La partie"),
    ("ul", [
        "**Repos** (60 secondes) : yeux ouverts, regard doux sur le paysage. Les 30 premières secondes servent "
        "à connaître ton signal calme, le reste à choisir le seuil. S'il y a trop de perturbations, le repos "
        "s'allonge de 30 secondes.",
        "**Seulement dans la Lanterne, 30 secondes d'essai de la tâche.** D'abord un encadré montre la tâche ; "
        "quand tu appuies sur ESPACE, l'encadré disparaît et il ne reste que la scène, car lire pendant la "
        "mesure ferait bouger les yeux. À la fin, le jeu dit si ton indice de concentration est monté "
        "nettement (au moins 0,3 écart-type au-dessus du repos), peu, ou si les perturbations n'ont pas permis "
        "de le savoir, et utilise la réponse pour mettre à jour les poids de l'indice (chapitre 8).",
        "**Manche** : le jeu répond à l'esprit. En haut il ne reste que « Manche 1/3 », ainsi le regard n'a "
        "rien à lire. Dans la Lanterne, l'énoncé de la tâche (la lettre, la catégorie ou le nombre de départ) "
        "est écrit, pâle, sur le papier de la lanterne ; il change chaque minute, avec un son léger, et pendant "
        "quelques secondes il se voit plus nettement. Le nombre et la durée des manches se choisissent sur "
        "l'écran qui précède la partie, avec les boutons en bas ; conseillé : 3 manches de 2 minutes.",
        "**Pause** entre les manches : d'abord le jeu te fait revoir ce que la manche a gagné, les points "
        "brodés un à un sur la grande balle (Temari) ou les clochettes qui se rallument l'une après l'autre "
        "(Lanterne), chacun avec sa note ; ESPACE passe. Puis on respire, on s'étire, et ESPACE continue. La "
        "pause dit de combien l'Alpha (Temari) ou l'indice de concentration (Lanterne) est monté par rapport au "
        "repos, combien de temps a été perdu à cause des perturbations et surtout à cause de laquelle.",
        "**Fin** : un poème de Ryōkan et une estampe de Hiroshige de la saison, les résultats, un encadré « Ce "
        "que cela veut dire » et le rapport.",
    ]),
    ("img", "12_temari_pausa.png", "La pause entre les manches du Temari : les points brodés pendant la manche réapparaissent un à un sur "
            "la grande balle, chacun avec sa note."),
    ("p", "Échap arrête la partie et demande quoi faire : S enregistre ce qu'il y a, X la jette, une autre touche "
          "continue. Tant que la question est ouverte, le temps de la manche ne court pas. Après X, pendant 6 "
          "secondes, un avis permet de changer d'avis : Z enregistre quand même la partie. **Signal interrompu.** "
          "Si la carte n'envoie pas de données pendant 4 secondes (câble débranché, batterie vide, connexion "
          "perdue), la partie s'arrête toute seule et dit quoi vérifier ; R reconnecte la carte, et quand les "
          "données reviennent la manche reprend là où elle était. Le temps sans signal ne compte pas, et le "
          "fichier de la partie note les interruptions."),
    ("h2", "Comment le jeu décide la récompense"),
    ("p", "Le seuil, c'est-à-dire le niveau que la mesure doit dépasser pour avoir la récompense, part de ton "
          "repos. Le jeu garde toutes les valeurs du repos et les met en ordre : au niveau Normal, dans la "
          "première manche le seuil est plus haut que 55 % des moments du repos, dans la deuxième que 62 %, dans "
          "la troisième et les suivantes que 70 %. Ainsi la récompense ne vient que quand tu fais mieux que ton "
          "repos, et un peu mieux à chaque manche."),
    ("tab", [
        "Niveau",
        "Manche 1",
        "Manche 2",
        "Manche 3 et suivantes",
    ], [
        [
            "Facile",
            "50 %",
            "55 %",
            "60 %",
        ],
        [
            "Normal",
            "55 %",
            "62 %",
            "70 %",
        ],
        [
            "Difficile",
            "62 %",
            "70 %",
            "80 %",
        ],
    ], [2.6, 2.2, 2.2, 3.2]),
    ("p", "Pendant une manche, le seuil ne peut que monter : toutes les 10 secondes, le jeu regarde les 30 "
          "dernières et, si la récompense est venue beaucoup plus souvent que l'objectif (environ la moitié du "
          "temps dans le Temari, les deux tiers dans la Lanterne), il le monte un peu. Il ne descend jamais "
          "sous le niveau de départ de la manche, et si à la fin d'une manche il est plus haut que le niveau "
          "de la suivante, la manche suivante part de là. Les moments où un signal de somnolence arrête la "
          "récompense ne comptent pas dans ce calcul. Si la récompense vient presque toujours ou presque "
          "jamais, à la fin le jeu suggère de changer de niveau."),
    ("p", "Les seuils sont des choix de conception, pas des valeurs tirées d'une étude : ils servent à faire en "
          "sorte que la récompense signale un changement par rapport au repos de ce jour-là, et non un état qui "
          "était déjà là."),
    ("p", "La récompense ne suit pas chaque instant : le jeu regarde la moyenne des 3 dernières secondes de "
          "signal propre, car d'un instant à l'autre l'EEG change presque au hasard. C'est pourquoi la balle et "
          "la lanterne répondent avec quelques secondes de retard : quand tu essaies quelque chose, attends 3 à 5 "
          "secondes avant d'en juger l'effet. La balle se colore et redevient grise, et la lumière grandit et "
          "baisse, à la même vitesse : elles restent allumées seulement tant que le signal reste au-dessus du "
          "seuil."),
    ("p", "Avant et après la partie, le jeu demande un nombre de 0 à 10 : dans Temari combien de calme tu "
          "ressens, dans Lanterne à quel point il te semble facile de te concentrer. On peut passer. À la fin les "
          "deux nombres apparaissent dans les résultats et restent dans les données ; avec le temps tu peux voir "
          "si les parties avec plus de récompense sont aussi celles où tu te sens mieux."),
    ("h1", "7. Les trois jeux"),
    ("h2", "Temari (calme)"),
    ("p", "Le temari est une balle brodée à la main, un jouet traditionnel japonais : on enroule un fil autour "
          "d'un cœur souple et on brode dessus des motifs colorés. Devant la cabane, la balle de Ryōkan reste "
          "immobile sur le pré, le centre à la hauteur de l'horizon, là où le regard se pose droit devant, et se "
          "colore quand l'Alpha de la nuque (moyenne de O1, O2, Pz) dépasse le seuil ; quand la récompense manque "
          "elle redevient grise. Elle ne bouge jamais et sa couleur change lentement et de façon uniforme, car "
          "suivre un objet des yeux et des effets visuels vifs font justement baisser l'Alpha de la nuque et "
          "dérangent les électrodes. Le paysage sert de miroir à l'esprit, avec des mouvements lents et petits : "
          "quand l'Alpha est loin du seuil il tombe plus de neige (pétales ou feuilles, selon la saison) et "
          "l'arbre se balance un peu ; quand l'esprit s'apaise la neige se raréfie et l'arbre s'arrête. Le signal "
          "principal est le son : le vent souffle fort quand l'esprit est agité et se tait quand il est calme, et "
          "tant que la balle est en couleur un bol chantant résonne, si bien qu'on peut suivre le jeu sans "
          "regarder. Le vent suit la plus haute des deux valeurs entre la couleur de la balle et la proximité de "
          "la mesure au seuil, avec quelques secondes de retard ; pendant le repos initial et les pauses il reste "
          "à mi-chemin, toujours pareil, pour ne pas changer la mesure de référence."),
    ("p", "Si la Thêta de la nuque grandit par rapport à l'Alpha plus qu'elle ne le faisait au repos, la "
          "récompense s'arrête : un rapport Thêta/Alpha qui monte est un signe de somnolence ou d'esprit qui "
          "vagabonde (Braboszcz et Delorme, 2011). C'est le rapport, et non la Thêta seule, qui distingue le "
          "calme de la somnolence, car dans la méditation l'Alpha et la Thêta grandissent souvent ensemble "
          "(Lomas et al., 2015). Joue les yeux ouverts : les fermer fait beaucoup monter l'Alpha et donnerait "
          "la récompense sans aucun changement de l'esprit (chapitre 8)."),
    ("p", "Chaque tranche de 20 secondes en couleur, cumulées d'une partie à l'autre, ajoute un point au "
          "chrysanthème brodé. Avec 48 points la balle est finie, elle entre dans la collection et on en commence "
          "une autre avec d'autres couleurs. Pendant la manche, le soir descend doucement sur le paysage."),
    ("img", "11_temari_ripresa.png", "Temari : la balle en couleur devant la cabane ; en haut, seulement le numéro de la manche."),
    ("p", "Les bandes sont personnelles : dans les 30 premières secondes de repos, le jeu cherche ton pic Alpha "
          "(la fréquence à laquelle ton Alpha est la plus forte, d'habitude entre 8 et 12 oscillations par "
          "seconde) et déplace l'Alpha et la Thêta autour de ce pic. Si le pic ne se voit pas clairement, les "
          "bandes 8-12 et 4-7 Hz restent. Le rapport dit quel pic a été trouvé."),
    ("p", "À la fin, l'encadré « Ce que cela veut dire » explique de combien ton Alpha est montée par rapport au "
          "repos dans chaque manche (en pourcentage), si elle a grandi d'une manche à l'autre, combien de temps a "
          "été perdu à cause des perturbations et comment cela s'est passé par rapport à la partie précédente."),
    ("img", "13_temari_fine.png", "La fin du Temari : les balles de la collection, le poème et l'encadré « Ce que cela veut dire »."),
    ("p", "**Comment aider la balle :** ne pas la pousser. Regard doux, mâchoire et épaules relâchées, "
          "respiration lente ; si une pensée arrive, la laisser passer."),
    ("h2", "Lanterne (concentration)"),
    ("p", "C'est le soir. Au centre de l'écran il y a une lanterne de papier qui ne bouge jamais, ainsi les yeux "
          "peuvent rester immobiles ou mi-clos. Tant que la concentration tient, la flamme monte et le halo "
          "s'élargit ; quand elle baisse, la lumière se resserre, en quelques secondes. Chaque seconde de bonne "
          "lumière réchauffe la couleur du papier et élargit la flaque de lumière sur le sol, qui ne revient pas "
          "en arrière. Toutes les 15 secondes de bonne lumière, une clochette sonne, chaque fois une note plus "
          "haute de la gamme pentatonique, et l'une des cinq clochettes suspendues sous la lanterne s'allume. Les "
          "clochettes permettent de suivre le jeu même les yeux mi-clos."),
    ("p", "Se concentrer, ici, veut dire garder vivante une tâche mentale silencieuse. Le jeu en suggère une (des "
          "mots avec une lettre, des choses d'une catégorie, des nombres à rebours), mais une tâche à toi "
          "convient aussi. Le jeu la mesure avec un indice de concentration fait de deux signaux, l'Alpha de la "
          "nuque et la Thêta du front, comparés à ton repos sans tâche, plus un frein pour la somnolence. Au "
          "début les deux parties pèsent autant. À chaque essai de la tâche, et avec le test des tâches, le jeu "
          "regarde laquelle des deux répond le plus chez toi, l'Alpha qui baisse ou la Thêta qui monte, et lui "
          "donne un peu plus de poids, car les mesures qui suivent le mieux l'attention changent d'une personne à "
          "l'autre (Fahimi et al., 2017). Les essais s'additionnent de partie en partie, donc les poids bougent "
          "lentement, et aucune des deux parties ne descend sous un cinquième. Un essai avec des signes de "
          "somnolence ne compte pas. Les poids utilisés sont écrits dans l'encadré final."),
    ("p", "**L'Alpha de la nuque** (O1, O2, Pz) baisse d'habitude quand l'esprit travaille sur des mots et des "
          "significations, et monte avec le calme et la détente ; avec certaines tâches tournées vers "
          "l'intérieur, comme le calcul mental, elle peut au contraire monter, et c'est pourquoi le jeu "
          "conseille des mots ou des catégories. **La Thêta du front** (Fz, FCz) grandit avec l'effort mental "
          "et avec la mémoire de travail, mais pas nettement chez tout le monde. **La Thêta de la nuque** "
          "monte avec la somnolence et avec les pensées qui vagabondent : le jeu ne compte que la Thêta qui "
          "monte plus à l'avant qu'à l'arrière, et si celle de la nuque dépasse ton repos d'un écart-type, la "
          "lanterne baisse jusqu'à n'être presque plus qu'une braise. L'indice d'engagement et les clignements "
          "vont dans les données mais ne décident pas la récompense. Les raisons de ces choix, avec les études "
          "sur lesquelles ils s'appuient, sont au chapitre 8."),
    ("p", "Fz est l'électrode au contact le plus fragile, et un contact qui se dégrade fait monter les ondes "
          "lentes et pourrait allumer la lanterne pour des raisons techniques. C'est pourquoi le jeu contrôle le "
          "bourdonnement du secteur sur Fz et FCz : s'il monte de plus de 4 fois par rapport au repos, la "
          "récompense est suspendue."),
    ("p", "Les clignements et les mouvements des yeux perturbent justement Fz et FCz : dans ces moments-là, la "
          "lanterne ne reçoit pas de récompense. Pour les reconnaître, le jeu regarde aussi AF7 et AF8, au-dessus "
          "des yeux, où un clignement est beaucoup plus grand. Qui cligne souvent verra la lanterne en pause une "
          "partie du temps ; le seuil ne s'adapte que sur les passages propres, donc les pauses ne rendent le jeu "
          "ni plus facile ni plus difficile."),
    ("img", "11_lanterna_ripresa.png", "Lanterne : la flamme haute, l'énoncé de la tâche écrit sur le papier, la flaque de lumière et les "
            "clochettes sous la lanterne."),
    ("p", "À la fin, l'encadré « Ce que cela veut dire » explique de combien l'indice de la Lanterne est monté "
          "par rapport au repos, ce qu'a fait l'Alpha de la nuque, pendant combien de temps il y avait de la "
          "somnolence et comment s'est passé l'essai de la tâche."),
    ("img", "13_lanterna_fine.png", "La fin de la Lanterne, avec l'encadré « Ce que cela veut dire »."),
    ("p", "**Comment garder la lanterne allumée :** reste sur la tâche même quand les mots ne viennent pas : "
          "chercher calmement compte autant que trouver. L'effort des muscles n'aide pas : si tu serres les dents "
          "ou le front, un coup de vent se lève, la flamme vacille et la récompense s'arrête. Se concentrer, ce "
          "n'est pas serrer."),
    ("h2", "Souffle"),
    ("p", "Le Souffle est un biofeedback du pouls et aide à se calmer avec la respiration, par exemple quand "
          "l'anxiété accélère le cœur. On respire en suivant la lune : elle s'ouvre à l'inspiration, se ferme à "
          "l'expiration. On peut le faire aussi les yeux fermés : le son suit la lune, quelle que soit la durée "
          "des phases : un accord clair qui grandit quand la lune s'ouvre, un accord plus grave qui diminue quand "
          "elle se ferme ; on entend donc quand changer de phase et combien chacune dure. Les deux sons se "
          "coupent avec l'option « Son de la respiration » des Réglages. La durée se choisit sur l'écran du "
          "Souffle : conseillé, 10 minutes."),
    ("p", "**L'onde du pouls.** Le cœur ne bat pas comme un métronome. Quand tu inspires il accélère un peu, "
          "quand tu expires il ralentit : par exemple il passe de 60 à 70 battements par minute et revient à 60, "
          "à chaque respiration. La différence, ici 10, est l'onde du pouls (en médecine, on l'appelle arythmie "
          "sinusale respiratoire, et elle est normale et saine). C'est surtout le nerf vague qui la produit, "
          "une sorte de frein du cœur qui se relâche à l'inspiration et se resserre à l'expiration ; son "
          "amplitude dépend pourtant aussi de la lenteur et de la profondeur de la respiration (chapitre 8). "
          "En respirant lentement, autour de 6 respirations par minute, la respiration, le pouls et les "
          "réflexes de la pression artérielle bougent ensemble et l'onde devient la plus ample possible : on "
          "appelle cela la résonance (Lehrer et Gevirtz, 2014). Le pouls suit la respiration avec un petit "
          "retard, qui se remarque davantage aux rythmes lents : la courbe rouge et la lune ne coïncident pas "
          "tout à fait, et c'est normal."),
    ("p", "Avec la ceinture, la partie commence par une **écoute** de deux minutes en respiration libre : la lune "
          "reste immobile et on respire comme ça vient. Puis la lune guide la respiration et à chaque respiration "
          "le jeu mesure l'onde, c'est-à-dire la différence entre le pouls le plus haut et le plus bas de cette "
          "respiration. La récompense vient pour chaque respiration où l'onde est au moins aussi ample que ton "
          "**onde habituelle** et suit le souffle avec régularité : le pouls monte et descend avec la lune, sans "
          "à-coups. L'onde habituelle est la médiane de tes cinq dernières séances ; les jours où l'onde est plus "
          "petite que d'habitude, la récompense va aux meilleures respirations de la séance, celles au-dessus de "
          "la médiane des douze dernières, et le jeu le dit à la fin ; la première fois, le jeu la mesure sur les "
          "six premières respirations après que la lune a fini de ralentir, et ne donne pas de récompense "
          "jusque-là. Avec la récompense, la lune s'entoure d'un halo doré. Dans la lune, une phrase dit à chaque "
          "respiration comment ça va : l'onde de la respiration qui vient de finir, combien il en fallait, et un "
          "conseil si ça ne suffisait pas (expirer lentement et jusqu'au bout, suivre la lune)."),
    ("p", "**Le panneau.** En bas à gauche, les barres de l'onde des dernières respirations, avec le chiffre de "
          "la dernière ; en haut à droite l'onde qui donne la récompense et le pouls ; en dessous, la courbe "
          "rouge du pouls au-dessus de la courbe en pointillés de la respiration guidée. S'il arrive trop peu de "
          "battements de la ceinture, un avis en haut à gauche dit que l'onde ne peut pas être bien mesurée et ce "
          "qu'il faut faire. Avec une ceinture qui envoie les vrais intervalles entre les battements, comme la "
          "Polar H10, le jeu calcule le pouls à partir de chacun d'eux ; sinon il utilise le pouls par minute de "
          "la ceinture, moyenné sur plusieurs battements, qui aplatit l'onde."),
    ("p", "**Le paysage et le retour au calme.** Le paysage suit ton pouls, comme un miroir. Quand le pouls moyen "
          "de la dernière respiration est au-dessus de ton pouls de repos, le vent se lève et l'étang sous la "
          "lune se ride ; quand il redescend, le vent tombe et l'étang redevient lisse. Quand le pouls atteint un "
          "nouveau minimum, ou redescend après une montée, une luciole s'allume, avec une note légère. Si au "
          "début le pouls est haut, au moins 5 au-dessus de ton repos, puis y revient, la cloche sonne et une "
          "étoile apparaît : c'est le retour au calme, et à la fin le jeu dit combien de temps il a fallu. Le jeu calcule seul ton pouls de repos : c'est la valeur du milieu (la médiane) des écoutes des dix dernières séances où tu as noté peu d'agitation (de 0 à 3). Il en faut au moins trois ; avant, il utilise la minute la plus basse des cinq dernières séances, et avant encore l'écoute de la séance elle-même. La valeur se met à jour seule : si tes écoutes calmes changent, la ligne les suit après quelques séances, alors qu'un seul jour inhabituel ne la déplace pas. Les lucioles vertes, elles, se comparent à l'écoute du jour, si bien que même un jour agité on voit quand le pouls redescend. Avant et après "
          "la séance, le jeu demande ton niveau d'agitation, de 0 à 10 : c'est le résultat qui compte le plus, "
          "car pendant une séance l'agitation change plus que le pouls. Avec « Libre : trouve ta façon », la lune "
          "reste immobile et personne ne guide le souffle : il n'y a que le paysage, et c'est toi qui découvres "
          "ce qui te calme. À la fin, un graphique montre le pouls de la séance, la ligne de ton repos, les "
          "lucioles et l'étoile s'il y en a eu une."),
    ("p", "**Avec le casque.** Si tu portes aussi le casque dans le Souffle, la calibration du jour précède la séance et l'EEG est seulement enregistré pendant le jeu. Le rapport complet montre alors, sous le pouls, les ondes de la nuque et du front (Delta, Thêta, Alpha, Bêta) toutes les 30 secondes par rapport à l'écoute, avec en gris les moments perturbés, et quelques mesures : l'Alpha de la nuque et sa fréquence, la Thêta du front, le rapport Thêta/Alpha comme signe de somnolence et, quand la lune guide, la différence de l'Alpha entre l'expiration et l'inspiration. Les études sur la respiration lente ne concordent pas (dans certaines l'Alpha monte, dans d'autres elle baisse) : le rapport compare la séance seulement à son écoute et ne porte aucun jugement."),
    ("p", "**Comment lire le paysage.** La référence est ton pouls de repos, ou l'écoute tant que le repos n'est "
          "pas connu. Le vent s'entend à peine quand ton pouls est à ta référence ou en dessous, et il grandit un "
          "peu à chaque battement par minute en plus, jusqu'au maximum à 12 battements au-dessus ; l'étang fait "
          "le contraire. Le vent se voit aussi dans les roseaux de la rive, qui se plient et oscillent. Le "
          "paysage utilise le pouls moyen de la dernière respiration, c'est-à-dire des 10 dernières secondes, "
          "parce que le pouls monte à chaque inspiration et descend à chaque expiration : quand tu essaies "
          "quelque chose (relâcher les épaules, expirer plus longtemps, laisser partir une pensée), attends 10 à "
          "20 secondes avant d'en regarder l'effet. La courbe rouge dans le panneau du bas montre au contraire le "
          "pouls instant par instant. Les lucioles ont deux couleurs. Une luciole jaune s'allume quand le pouls "
          "descend sous la valeur la plus basse des 3 dernières minutes, elles peuvent donc arriver aussi tard "
          "dans la séance. Une luciole verte, avec une note un peu plus grave, s'allume quand le pouls, après une "
          "montée, redescend d'au moins 7 battements et se trouve au moins 3 sous le pouls de l'écoute de cette "
          "séance ; il en vient au plus une par minute. Quand le pouls reste au repos, c'est-à-dire sur la ligne "
          "pointillée du graphique final ou au plus un battement au-dessus, toutes les 20 secondes d'affilée une "
          "petite étoile s'allume dans le ciel, avec le son d'une cloche lointaine ; les sorties de moins de 5 "
          "secondes n'interrompent pas le compte, et les étoiles restent allumées jusqu'à la fin. Respire de "
          "façon confortable : si tu retiens ton souffle, le pouls descend quelques secondes puis remonte quand "
          "tu reprends, et ce qui compte, c'est où il reste dans l'ensemble. Les lucioles commencent après les 45 "
          "premières secondes et sont espacées d'au moins 12 secondes. Une respiration très profonde fait monter "
          "le pouls pendant l'inspiration : le vent peut grandir quelques secondes même pendant que tu te calmes."),
    ("p", "**La recherche de la respiration.** La lune part un peu plus vite que la respiration de tous les jours "
          "(la première fois à 9 respirations par minute) et ralentit doucement. Puis elle cherche la respiration "
          "qui te donne l'onde la plus ample : elle essaie des respirations voisines de la meilleure connue, en "
          "changeant le rythme (entre 4,5 et 7,5 respirations par minute, une demi-respiration à la fois) ou la "
          "proportion entre inspiration et expiration (d'égales jusqu'à une expiration deux fois plus longue)."),
    ("p", "Chaque essai dure environ 40 secondes et il est placé entre deux passages de la respiration de "
          "référence, la meilleure connue. L'onde de chaque passage se mesure sur ses 30 dernières secondes, car "
          "le cœur met quelques respirations à s'adapter. Le gain d'un essai est son onde moins la moyenne des "
          "deux références voisines. Un essai gagne s'il élargit l'onde d'au moins 4 battements, et ne devient la "
          "nouvelle référence que s'il gagne une deuxième fois, dans la même séance ou une suivante, avec un gain "
          "moyen d'au moins 2 battements. L'onde d'une même respiration varie beaucoup d'un passage à l'autre, et "
          "une respiration plus lente laisse au pouls plus de temps pour monter et descendre : avec une seule "
          "victoire, la recherche suivrait le hasard et glisserait vers la respiration la plus lente. Si pendant "
          "un essai le pouls moyen monte de 4 battements au-dessus de la référence, l'essai s'interrompt : cette "
          "respiration était fatigante. Les essais se font seulement dans les premières minutes de la séance, 4 "
          "au plus et pas plus de la moitié ; ensuite la lune garde la meilleure respiration jusqu'à la fin, pour "
          "que le pouls ait le temps de se poser, et la phrase dans la lune le dit. Quand la meilleure "
          "respiration reste la même pendant deux séances de suite, la lune fait au plus un essai par séance. Le "
          "jeu retient la meilleure respiration, les essais faits et ceux à confirmer, et la fois suivante repart "
          "de là."),
    ("p", "**Pourquoi une recherche personnelle, et pourquoi la récompense suit l'onde.** Chaque personne a "
          "son rythme de résonance, chez les adultes d'habitude entre 4,5 et 6,5 respirations par minute "
          "(Shaffer et Meehan, 2020) ; la manière de le chercher, avec des références et des essais alternés, "
          "est un choix de ce jeu. L'onde répond à chaque respiration, donc la récompense arrive tout de suite "
          "quand la respiration fonctionne ; le pouls moyen, lui, change peu au cours d'une séance (Shao et "
          "al., 2024), et c'est pourquoi le jeu ne l'utilise pas comme récompense. Les raisons, avec les "
          "études, sont au chapitre 8."),
    ("img", "21_respiro_onda.png", "Souffle : dans la lune le commentaire sur la respiration qui vient de finir, le halo doré de la "
            "récompense, le pouls (rouge) et les barres de l'onde pour chaque respiration."),
    ("p", "À la fin, les chiffres disent pendant combien de minutes tu as respiré avec la lune, le pouls pendant "
          "l'écoute et dans la dernière minute, de combien de battements le pouls est monté et descendu en "
          "moyenne à chaque respiration (à côté, de combien d'habitude) et combien de lucioles se sont allumées, "
          "l'agitation avant et après et, s'il y en a eu un, le temps du retour au calme ; à droite, un graphique "
          "montre le pouls de la séance. L'encadré « Ce que cela veut dire » les explique : si le pouls a baissé, "
          "comment il avait changé lors des séances précédentes, si l'onde a été plus ou moins ample que "
          "d'habitude, combien de respirations ont été récompensées, quelles respirations ont été essayées et "
          "laquelle est la meilleure jusqu'ici. S'il est arrivé trop peu de battements de la ceinture, l'encadré "
          "commence par le dire."),
    ("img", "22_respiro_fine.png", "La fin du Souffle, avec l'encadré « Ce que cela veut dire »."),
    ("nota", "Respirer par le nez sans forcer. Si la tête tourne, revenir à une respiration libre. Le Souffle ne "
             "remplace pas les médicaments ou les soins pour le cœur : si le pouls est très rapide sans raison, avec "
             "une douleur dans la poitrine, un souffle court ou des évanouissements, il faut un médecin."),
    ("h1", "8. Les bases scientifiques des jeux"),
    ("p", "Ce chapitre explique, jeu par jeu, ce que mesure Ryōkan, pourquoi il a choisi justement cette "
          "mesure, ce qu'en disent les études et quelles parties sont au contraire des choix faits pour ce "
          "jeu. Les paragraphes qui commencent par « Ce que disent les études » rapportent des résultats "
          "publiés, avec l'auteur et l'année ; ceux qui commencent par « Choix de conception » décrivent des "
          "règles et des chiffres décidés pour le jeu, qu'aucune étude n'a mis à l'épreuve. Les références "
          "complètes sont à la fin du guide, dans « Exemples de littérature de référence »."),
    ("h2", "Ce que le jeu mesure et ce qu'il ne peut pas dire"),
    ("p", "Ryōkan enregistre deux signaux : l'activité électrique du cerveau recueillie par les électrodes du "
          "casque (EEG) et le pouls transmis par la ceinture. À partir de ces signaux, il calcule quelques "
          "chiffres et les compare, moment par moment, à ceux du repos au début de la même partie. La "
          "récompense dit seulement qu'un chiffre s'est déplacé dans la direction voulue par rapport à ce "
          "repos. Elle ne dit pas que tu médites, que tu es dans un état de concentration au sens absolu ou "
          "que le cerveau et le cœur vont bien. Ryōkan n'est pas un dispositif médical : il ne fait pas de "
          "diagnostic, ne soigne pas, et ses chiffres ne peuvent pas être comparés à ceux d'un EEG ou d'un "
          "électrocardiogramme cliniques, ni à ceux d'une autre personne."),
    ("p", "Le neurofeedback repose sur l'apprentissage par renforcement : si un état du cerveau est récompensé "
          "tout de suite, il devient avec le temps plus facile à retrouver (Sitaram et al., 2017). Que cet "
          "apprentissage apporte des bénéfices hors de la séance est en revanche discuté. Dans beaucoup "
          "d'études, les personnes qui reçoivent une fausse récompense, qui ne suit pas leur propre cerveau, "
          "progressent presque autant que celles qui reçoivent la vraie, et une partie de l'effet semble venir "
          "des attentes, de la motivation et du fait même de s'arrêter en silence (Thibault et Raz, 2017). "
          "C'est pourquoi un large groupe de chercheurs demande que les études comparent la vraie récompense à "
          "une fausse et décrivent avec précision ce qu'elles ont mesuré (Ros et al., 2020). Ryōkan n'a pas "
          "été testé dans une étude de ce type ; le test d'honnêteté du mode développeur (chapitre 11) permet "
          "cependant à chacun un petit contrôle du même genre sur ses propres parties."),
    ("h2", "Le signal EEG et comment le jeu le nettoie"),
    ("p", "L'EEG est fait d'oscillations superposées. On les décrit par leur fréquence, c'est-à-dire combien "
          "de fois elles oscillent en une seconde (hertz, Hz), et on les regroupe en bandes : la Thêta entre 4 "
          "et 8 Hz, l'Alpha entre 8 et 12 Hz, la Bêta au-dessus de 13 Hz. La puissance d'une bande dit à quel "
          "point cette oscillation est forte dans un passage du signal. Chaque quart de seconde, le jeu "
          "calcule la puissance des bandes sur la dernière seconde de signal et l'exprime en échelle "
          "logarithmique : ainsi, un doublement compte de la même façon que l'onde soit faible ou forte."),
    ("p", "**Bandes personnelles.** La fréquence à laquelle l'Alpha est la plus forte, le pic Alpha, change "
          "d'une personne à l'autre, d'habitude entre 8 et 12 Hz, et change aussi avec l'âge. Klimesch (1999) "
          "propose pour cela de ne pas utiliser de bandes fixes mais de les construire autour du pic de "
          "chacun. Dans les 30 premières secondes du repos, le jeu cherche le pic sur O1, O2 et Pz après avoir "
          "retiré la tendance de fond du spectre, c'est-à-dire la baisse régulière de la puissance de l'EEG "
          "quand la fréquence augmente, comme le proposent Donoghue et al. (2020), et ne l'accepte que s'il "
          "ressort clairement. À partir de là, l'Alpha va de 2 Hz sous le pic à 2 Hz au-dessus, la Thêta de la "
          "nuque de 6 à 3 Hz sous le pic (pas sous 3,5 Hz) et la Thêta du front de 4 Hz à 2 Hz sous le pic (au "
          "plus 8 Hz). Sans pic net, les bandes 8-12, 4-7 et 4-8 Hz restent. Le principe vient de la "
          "littérature ; les limites précises des bandes sont une adaptation choisie pour le jeu."),
    ("p", "**La comparaison avec le repos.** Deux outils statistiques reviennent souvent. L'écart-type mesure "
          "de combien les valeurs du repos s'éloignent d'habitude de leur moyenne ; le score z dit de combien "
          "d'écarts-types une valeur se trouve au-dessus ou en dessous de la moyenne du repos, et permet "
          "d'additionner des mesures différentes sur la même échelle. Un quantile est la valeur sous laquelle "
          "tombe une certaine part des moments du repos : le quantile 0,70 est plus haut que 70 % de ces "
          "moments. La référence est toujours le repos de la même partie, les yeux ouverts, car le signal "
          "change d'un jour à l'autre et d'une personne à l'autre plus qu'il ne change avec l'état de "
          "l'esprit."),
    ("p", "**Les artefacts.** Une bonne part de ce qui arrive aux électrodes ne vient pas du cerveau. Les "
          "clignements et les mouvements des yeux produisent des ondes lentes, entre 0,5 et 6 Hz, qui tombent "
          "justement dans la bande Thêta ; les muscles de la mâchoire et du front produisent une activité "
          "rapide, mesurée ici entre 25 et 45 Hz ; la tête qui bouge déplace les électrodes sur la peau. Le "
          "jeu reconnaît ces perturbations avec les seuils de la calibration du jour (la moitié de la réponse "
          "de chaque geste), avec le gyroscope et l'accéléromètre de la carte et avec la limite de saturation, "
          "et dans les quarts de seconde perturbés il ne mesure pas et ne récompense pas. Dans la Lanterne, "
          "les précautions sont plus grandes, car un clignement sur Fz et FCz pourrait ressembler à de la "
          "Thêta : AF7 et AF8, au-dessus des yeux, servent de sentinelles, et si le bourdonnement du secteur "
          "sur Fz ou FCz grandit de plus de 4 fois par rapport au repos, signe que le contact se dégrade, la "
          "récompense est suspendue."),
    ("p", "**Ce que permet la carte.** La Knight Board utilise des électrodes sèches et une seule référence, "
          "la pince au lobe. Sans gel, le contact avec la peau est moins stable et le signal est plus bruité "
          "que celui d'un EEG de laboratoire. Le jeu en tient compte en comparant chaque mesure au repos de la "
          "même partie plutôt qu'à des valeurs publiées, qui ne vaudraient pas avec cette carte."),
    ("p", "**Choix de conception : moyenne sur 3 secondes et seuils qui montent.** D'une seconde à l'autre, la "
          "puissance estimée sur une fenêtre courte change presque au hasard, et une récompense qui suivrait "
          "chaque instant s'allumerait et s'éteindrait sans cesse. La récompense regarde donc la moyenne des 3 "
          "dernières secondes de signal propre, et après une perturbation elle ne repart que quand au moins la "
          "moitié de ces 3 secondes est propre ; en contrepartie, la réponse arrive avec quelques secondes de "
          "retard. Les seuils suivent le principe du renforcement progressif décrit pour le neurofeedback "
          "(Sitaram et al., 2017) : on récompense ce qui va un peu mieux que le repos et on monte la barre "
          "quand la récompense devient trop facile. Chaque manche a un plancher, un quantile du repos lissé de "
          "la même façon, qui grandit d'une manche à l'autre selon le niveau. Le seuil part du plus haut entre "
          "le plancher et le seuil atteint dans la manche précédente ; pendant la manche il ne peut que "
          "monter, quand dans les 30 dernières secondes la récompense est venue plus souvent que l'objectif "
          "(55 % du temps dans le Temari, 65 % dans la Lanterne) d'au moins 15 points, et il ne descend "
          "jamais. Les quantiles, les objectifs, les 3 secondes et les pas de montée ont été réglés sur des enregistrements d'essai faits pendant le développement : ce sont des points de départ raisonnables, pas des valeurs optimales."),
    ("h2", "Temari : l'Alpha de la nuque"),
    ("p", "**Ce qu'il mesure.** La puissance Alpha moyenne de O1, O2 et Pz, dans la bande personnelle. La "
          "récompense vient quand la moyenne des 3 dernières secondes dépasse le seuil et que le rapport entre "
          "la Thêta et l'Alpha de la nuque reste sous la valeur qui, pendant le repos, n'était dépassée que "
          "dans 20 % des moments."),
    ("p", "**Ce que disent les études.** L'Alpha de la nuque est plus forte dans l'éveil détendu et baisse "
          "quand les yeux s'ouvrent et que le cerveau traite ce qu'il voit (Barry et al., 2007), ou quand "
          "l'attention s'engage sur des stimuli extérieurs ou sur une tâche (Foxe et Snyder, 2011 ; Klimesch, "
          "1999). Dans les études sur la méditation de pleine conscience (mindfulness), on trouve plus souvent "
          "une Alpha et une Thêta plus hautes qu'au repos, mais pas dans toutes, et avec des méthodes très "
          "différentes entre elles (Lomas et al., 2015) ; les premières études sur le zazen décrivaient déjà "
          "une Alpha qui grandit les yeux ouverts chez des personnes qui pratiquaient depuis longtemps "
          "(Kasamatsu et Hirai, 1966). Dans le passage de l'éveil au sommeil, en revanche, l'Alpha baisse et "
          "la Thêta monte (Klimesch, 1999)."),
    ("p", "**Ce que la mesure ne distingue pas.** L'Alpha qui monte n'est pas un signe spécifique de calme. "
          "Elle monte beaucoup quand on ferme les yeux (Barry et al., 2007), et le repos de référence se fait "
          "les yeux ouverts : les yeux fermés, la récompense viendrait sans aucun changement de l'esprit, "
          "c'est pourquoi on joue les yeux ouverts et le regard doux. Sur les pensées qui vagabondent, les "
          "études ne s'accordent pas : dans certaines, les yeux fermés et l'attention sur la respiration, "
          "l'esprit qui vagabonde fait baisser l'Alpha et monter la Thêta (Braboszcz et Delorme, 2011 ; "
          "Rodriguez-Larios et Alaerts, 2021), dans une autre, avec des personnes débutantes, il fait monter "
          "l'Alpha (Rodriguez-Larios et al., 2021). La récompense du Temari ne sait donc pas distinguer un "
          "calme vigilant d'une détente distraite, ni de la première somnolence tant que celle-ci ne fait pas "
          "monter la Thêta."),
    ("p", "**Choix de conception.** Le frein pour la somnolence utilise le rapport entre Thêta et Alpha et non "
          "la Thêta seule : dans la méditation, les deux grandissent souvent (Lomas et al., 2015), et un frein "
          "sur la seule Thêta arrêterait justement les moments réussis, alors que le rapport monte quand la "
          "Thêta grandit et que l'Alpha baisse, comme dans la somnolence. La valeur du frein, les 20 % les "
          "plus hauts du repos, est un choix. La balle ne bouge pas et change de couleur lentement, et la "
          "neige, l'arbre et le vent bougent peu et doucement, car les choses en mouvement dans le champ "
          "visuel font baisser l'Alpha de la nuque : un paysage qui s'agiterait quand l'Alpha est basse "
          "pourrait la faire baisser encore plus. C'est pourquoi le signal principal est le son. Pendant le "
          "repos et les pauses, le paysage reste toujours pareil, ainsi la référence se mesure avec le même "
          "stimulus."),
    ("h2", "Lanterne : l'indice de concentration"),
    ("p", "Dans la Lanterne, se concentrer veut dire rester sur une tâche mentale silencieuse au lieu de "
          "glisser vers le calme, la somnolence ou les pensées qui vagabondent. Le jeu le mesure avec un "
          "indice qui combine deux signaux, tous deux exprimés en scores z par rapport au repos de la même "
          "partie :"),
    ("nota", "indice = poids de l'Alpha × (− z de l'Alpha de la nuque) + poids de la Thêta × (z de la Thêta du "
             "front − z de la Thêta de la nuque)"),
    ("p", "La première partie grandit quand l'Alpha de la nuque (O1, O2, Pz) descend sous le repos ; la "
          "seconde quand la Thêta de Fz et FCz monte plus que celle de la nuque. La récompense vient quand la "
          "moyenne des 3 dernières secondes de l'indice dépasse le seuil, à condition que la Thêta de la nuque "
          "ne dépasse pas le repos d'un écart-type (le frein pour la somnolence), que le front et la nuque "
          "soient propres, qu'AF7 et AF8 ne voient pas de clignements, qu'il n'y ait pas d'effort des muscles "
          "et que le contact du front tienne."),
    ("p", "**Ce que disent les études sur l'Alpha.** L'Alpha de la nuque baisse quand l'esprit s'engage. Selon "
          "Klimesch (1999), sa partie la plus rapide baisse en particulier avec les tâches de mémoire "
          "sémantique, celles qui travaillent sur le sens des mots, comme chercher des mots ou des éléments "
          "d'une catégorie ; selon Foxe et Snyder (2011), l'Alpha fonctionne comme un filtre, qui monte sur "
          "les zones qui doivent ignorer ce qui arrive des sens et baisse là où le traitement est en cours. "
          "Avec l'attention tournée vers l'intérieur, pourtant, l'Alpha postérieure peut aussi monter (Benedek "
          "et al., 2014 ; Magosso et al., 2019), et le calcul mental tend à la faire monter : c'est pourquoi "
          "le jeu conseille des mots ou des catégories et déconseille le compte à rebours."),
    ("p", "**Ce que disent les études sur la Thêta.** La Thêta frontale médiane, l'onde de 4-8 Hz qui apparaît "
          "au-dessus du front, au centre, naît dans le cortex préfrontal médian (Ishii et al., 1999) et "
          "grandit avec l'effort mental et avec la mémoire de travail, c'est-à-dire la capacité de garder "
          "quelque chose en tête pendant quelques secondes pendant qu'on l'utilise (Klimesch, 1999 ; Mitchell "
          "et al., 2008). Elle grandit aussi dans la méditation qui rassemble l'attention sur un objet "
          "(Aftanas et Golocheikine, 2001 ; Kubota et al., 2001), et Brandmeyer et Delorme (2020) l'ont "
          "utilisée comme neurofeedback pour entraîner ce type de méditation. Elle n'est pas bien visible chez "
          "tout le monde (Mitchell et al., 2008). La Thêta qui monte sur toute la tête, surtout à l'arrière, "
          "accompagne en revanche la somnolence et les pensées qui vagabondent (Braboszcz et Delorme, 2011 ; "
          "Rodriguez-Larios et Alaerts, 2021) : c'est pourquoi l'indice ne compte que la Thêta qui monte plus "
          "à l'avant qu'à l'arrière, et le frein utilise la Thêta de la nuque."),
    ("p", "**Mesures essayées et laissées de côté.** L'indice d'engagement, le rapport entre la Bêta et la "
          "somme de l'Alpha et de la Thêta sur Cz et Fz (Pope et al., 1995), ne distinguait pas la tâche du "
          "repos dans les enregistrements d'essai, et le jeu ne fait que l'enregistrer. Le rapport entre Thêta "
          "et Bêta utilisé dans les protocoles de neurofeedback pour le trouble du déficit de l'attention avec "
          "hyperactivité (TDAH) a une valeur discutée même comme signe de ce trouble (Arns et al., 2013), et "
          "dans les enregistrements d'essai il montait pendant les tâches au lieu de baisser. Les clignements "
          "augmentent aussi bien avec l'effort de chercher des mots qu'avec l'esprit qui vagabonde (Smilek et "
          "al., 2010) : ils ne peuvent donc pas servir de récompense et servent seulement à reconnaître les "
          "perturbations. La puissance entre 12 et 15 Hz sur Cz, le rythme sensorimoteur d'autres protocoles, "
          "n'avait pas de pic propre dans les enregistrements d'essai et suivait l'Alpha."),
    ("p", "**Choix de conception : les poids personnels.** Au début, les deux parties pèsent autant, car ce "
          "sont les deux signes d'engagement mental les plus cités dans les études sur des groupes de "
          "personnes et aucun des deux ne vaut pour tout le monde. Les mesures EEG qui suivent le mieux "
          "l'attention changent pourtant d'une personne à l'autre : c'est ce que montrent par exemple Fahimi "
          "et al. (2017) chez des enfants avec un TDAH, et le jeu en reprend le principe, pas la méthode. À "
          "chaque essai de la tâche de 30 secondes, et à chaque bloc du test des tâches, le jeu mesure de "
          "combien d'écarts-types l'Alpha de la nuque a baissé et la partie Thêta est montée par rapport au "
          "repos. Les réponses s'additionnent de partie en partie, pondérées par les secondes de signal "
          "propre, et l'estimation de chaque partie est tirée vers une réponse de départ égale pour les deux, "
          "qui compte comme deux minutes d'essais : avec peu d'essais, les poids restent presque à égalité. Le "
          "poids de l'Alpha est 0,5 plus la différence entre les deux estimations, et aucune partie ne descend "
          "sous 0,2. Les essais avec la Thêta de la nuque haute, signe de somnolence, ne comptent pas, et le "
          "jeu utilise les 30 dernières réponses. Tous ces chiffres sont des choix."),
    ("p", "**Limites.** Les deux parties de l'indice ont des significations que les études ne donnent pas pour "
          "certaines, et l'Alpha de la nuque baisse aussi quand on regarde autour de soi : le jeu tient le "
          "regard immobile sur la lanterne et suspend la récompense lors des mouvements des yeux, mais il ne "
          "peut pas exclure tout effet visuel. La Thêta du front est petite et, avec des électrodes sèches, "
          "elle est proche par sa fréquence et par sa position des perturbations des yeux. Le z se calcule sur "
          "environ 30 secondes de repos, qui donnent une estimation approximative de sa variabilité. L'indice "
          "a été choisi en analysant les enregistrements d'essai faits pendant le développement ; avec d'autres "
          "personnes et d'autres tâches, il peut répondre autrement, et c'est pour cela que les poids "
          "s'adaptent."),
    ("h2", "Souffle : l'onde du pouls"),
    ("p", "**Ce qu'il mesure.** La ceinture transmet le pouls par minute et, si elle les mesure, les "
          "intervalles entre un battement et le suivant (intervalles RR, en millisecondes). À partir de là, le "
          "jeu tire l'onde du pouls de chaque respiration, c'est-à-dire la différence entre le pouls le plus "
          "haut et le plus bas de cette respiration, et la cohérence : la part de la variation du pouls dans "
          "les deux dernières respirations qui suit une onde régulière ayant la période de la respiration, une "
          "fois retirée la dérive lente (de 0 à 1 ; ici le mot désigne cette mesure, pas les indices de "
          "cohérence d'autres programmes). La récompense vient pour chaque respiration où l'onde atteint "
          "l'onde habituelle et où la cohérence est d'au moins 0,7. Quand les intervalles sont vrais, le "
          "rapport final calcule aussi la RMSSD, la racine de la moyenne des carrés des différences entre "
          "intervalles successifs : une mesure que les études utilisent souvent pour l'action du nerf vague "
          "sur le cœur, et qui n'entre pas dans la récompense."),
    ("p", "**Ce que disent les études.** L'onde du pouls qui suit la respiration s'appelle arythmie sinusale "
          "respiratoire (RSA). En respirant lentement, autour de 6 respirations par minute, le rythme de la "
          "respiration coïncide avec celui des réflexes qui règlent la pression artérielle et l'onde devient "
          "beaucoup plus ample : c'est la résonance sur laquelle repose le biofeedback de la variabilité du "
          "pouls (Lehrer et Gevirtz, 2014 ; Lehrer et al., 2000). Le rythme de résonance change d'une personne "
          "à l'autre, chez les adultes d'habitude entre 4,5 et 6,5 respirations par minute, et la méthode "
          "conseillée pour le trouver met parmi les critères principaux justement l'amplitude entre le pouls "
          "le plus haut et le plus bas et la synchronie entre pouls et respiration (Shaffer et Meehan, 2020), "
          "les deux mesures que le jeu récompense. Des entraînements de plusieurs semaines avec ce biofeedback "
          "s'accompagnent d'une baisse du stress et de l'anxiété déclarés (Goessl et al., 2017) et, dans 58 "
          "études contrôlées, d'effets faibles à modérés, plus grands pour l'anxiété, la dépression et la "
          "colère (Lehrer et al., 2020)."),
    ("p", "**Ce qui ne se produit pas en une séance.** Pendant une séance, la respiration lente fait monter "
          "nettement la RMSSD (Laborde et al., 2022 ; You et al., 2021), mais le pouls moyen change peu : "
          "selon une méta-analyse, il ne baisse pas de façon significative pendant la pratique et baisse un "
          "peu après les interventions, qui durent souvent plusieurs séances (Shao et al., 2024). C'est "
          "pourquoi le pouls moyen ne sert pas de récompense, et le paysage, les lucioles et les étoiles sont "
          "un miroir et un encouragement. Sur la proportion entre inspiration et expiration, les résultats "
          "divergent : une expiration plus longue a augmenté la variabilité du pouls et le sentiment de "
          "détente dans une étude (Van Diest et al., 2014), n'a changé ni le pouls ni la variabilité dans deux "
          "études plus récentes à 6 respirations par minute (Meehan et Shaffer, 2024) et n'a pas fait de "
          "différence sur l'anxiété dans un entraînement de douze semaines (Birdee et al., 2023). Le jeu la "
          "traite donc comme une chose à essayer sur soi, entre une expiration égale à l'inspiration et une "
          "expiration deux fois plus longue."),
    ("p", "**Ce que la mesure ne distingue pas.** L'amplitude de l'onde dépend de l'action du nerf vague, mais "
          "aussi de la lenteur et de la profondeur de la respiration (Grossman et Taylor, 2007) : une onde "
          "plus ample ne veut pas dire à elle seule un système nerveux plus calme, et une respiration très "
          "profonde l'élargit pour des raisons mécaniques. Le seuil de cohérence récompense la respiration "
          "régulière qui suit la lune plus que la respiration forcée. Avec les ceintures qui n'envoient que le "
          "pouls par minute, déjà moyenné sur plusieurs battements, l'onde paraît plus petite qu'en réalité et "
          "la RMSSD n'est pas fiable (chapitre 2)."),
    ("p", "**Choix de conception.** L'onde habituelle est la médiane des cinq dernières séances ; les jours où "
          "l'onde est plus basse, la récompense va aux meilleures respirations de la séance, celles au-dessus "
          "de la médiane des douze dernières. Le seuil de cohérence de 0,7 se situe entre les valeurs "
          "observées dans les séances d'essai en suivant la lune (0,8-0,95) et en respirant librement "
          "(0,3-0,5). La recherche de la respiration alterne des passages de 40 secondes de la meilleure "
          "respiration connue et d'une respiration voisine, et ne change de référence qu'après deux victoires "
          ": c'est une version abrégée des protocoles standard, qui essaient chaque rythme pendant environ "
          "deux minutes, et sa fiabilité n'a pas été vérifiée. Les preuves sur la stabilité du rythme de "
          "résonance dans le temps sont elles aussi encore rares (Shaffer et Meehan, 2020)."),
    ("p", "**Le paysage et le pouls de repos.** Le paysage compare le pouls moyen des 10 dernières secondes à "
          "ton pouls de repos, la médiane des écoutes des séances où tu te sentais calme. Le jeu utilise la "
          "médiane de plusieurs jours car le pouls au repos change d'un jour à l'autre avec le sommeil, la "
          "fatigue ou l'activité physique, et pour suivre l'état d'une personne on conseille des moyennes sur "
          "plusieurs jours plutôt que des valeurs isolées (Buchheit, 2014). Les règles des lucioles et des "
          "étoiles, un nouveau minimum des 3 dernières minutes, une redescente de 7 battements après une "
          "montée, 20 secondes d'affilée au repos, sont des choix de conception réglés sur quelques séances d'essai ; une luciole peut aussi s'allumer à cause des oscillations spontanées du "
          "pouls."),
    ("p", "**Comment lire le résultat.** La comparaison entre le pouls de l'écoute et celui de la dernière "
          "minute se lit avec prudence : quand une séance commence dans l'agitation, le pouls tend à baisser "
          "du seul fait de rester immobile en position assise, avec ou sans respiration guidée. Pour une seule séance, "
          "la note d'agitation avant et après en dit plus ; dans le temps, ce qui compte, c'est si l'agitation "
          "de départ change au fil des semaines, et c'est aussi ce que mesurent les études sur les "
          "entraînements."),
    ("h2", "Ce que chaque jeu entraîne et comment savoir si ça marche"),
    ("p", "La récompense compare chaque moment à ton repos du jour, et le seuil s'adapte : une récompense "
          "fréquente, à elle seule, dit peu. Ce qui compte, c'est de combien la mesure dépasse le repos dans "
          "une partie et comment ce gain change dans le temps, avec ce que tu ressens, que le jeu demande par "
          "la note avant et après."),
    ("tab", [
        "Jeu",
        "Ce qu'il entraîne",
        "Signe dans une partie",
        "Signe dans le temps",
    ], [
        [
            "Temari",
            "le calme vigilant : esprit calme mais éveillé",
            "l'Alpha de la nuque monte au-dessus du repos à chaque manche, plus dans les dernières ; le frein "
            "pour la somnolence intervient peu",
            "au fil des semaines le gain sur le repos grandit, ou la balle se colore plus tôt dans la manche ; "
            "la note de calme après la partie monte",
        ],
        [
            "Lanterne",
            "rester sur une tâche mentale",
            "l'indice monte au-dessus du repos, l'Alpha de la nuque baisse, peu de somnolence",
            "le gain grandit ou arrive plus tôt ; l'essai de la tâche répond plus souvent nettement",
        ],
        [
            "Souffle",
            "se calmer avec la respiration",
            "beaucoup de respirations avec l'onde ample et régulière ; l'agitation après est plus basse "
            "qu'avant",
            "l'agitation de départ baisse au fil des semaines ; l'onde habituelle reste stable ou grandit ; la "
            "meilleure respiration se stabilise",
        ],
    ], [2.4, 3.8, 5.2, 5.2]),
    ("p", "Une évolution se lit sur beaucoup de parties, jouées si possible à la même heure et dans des "
          "conditions semblables : le signal change avec le sommeil, le café, le contact des électrodes et le "
          "niveau choisi, et une seule partie dit peu. La comparaison de l'« Évolution » dans le Journal, les "
          "cinq dernières parties contre les cinq précédentes, est une première indication et non une preuve. "
          "Même une récompense qui grandit se lit avec prudence : elle peut grandir parce qu'on apprend, mais "
          "aussi parce que ce jour-là le repos était plus agité et plus facile à dépasser. Ce que l'on "
          "entraîne, c'est reconnaître et retrouver un état. Les études sur les programmes d'entraînement de "
          "l'esprit ne montrent pas d'amélioration de l'attention, de la mémoire ou de l'intelligence dans la "
          "vie de tous les jours (Melby-Lervåg et al., 2016 ; Simons et al., 2016), et pour le neurofeedback "
          "la même question reste ouverte (Thibault et Raz, 2017)."),
    ("h2", "Limites communes aux trois jeux"),
    ("ul", [
        "Les seuils, les freins, les poids et les règles des récompenses ont été réglés sur des enregistrements d'essai faits pendant le développement et n'ont pas encore été vérifiés sur un groupe de personnes.",
        "La carte utilise des électrodes sèches et une seule référence, et son signal n'a pas été comparé à un "
        "EEG de laboratoire enregistré au même moment.",
        "Les artefacts sont reconnus avec des seuils simples : quelques petites perturbations peuvent passer, "
        "et quelques passages propres peuvent être écartés.",
        "Le lien entre les mesures choisies et le calme, la concentration ou l'apaisement est documenté dans "
        "les études sur des groupes de personnes, mais aucune mesure n'est spécifique : le même changement "
        "peut avoir des causes différentes chez des personnes différentes.",
        "Ryōkan n'a pas été testé dans une étude contrôlée, et l'efficacité du neurofeedback hors de la séance "
        "est encore discutée.",
    ]),
    ("h1", "9. Les perturbations pendant le jeu"),
    ("p", "Quand le jeu voit une perturbation, ce quart de seconde n'est ni mesuré ni récompensé. Pendant la "
          "manche, aucun avertissement n'apparaît, pour ne pas distraire ; dans la pause, le jeu dit combien de "
          "temps a été perdu et surtout à cause de quelle perturbation. Il suffit de revenir au calme et à "
          "l'immobilité."),
    ("tab", [
        "Perturbation",
        "Ce que le jeu a vu",
    ], [
        [
            "une électrode ne touche plus",
            "le signal a atteint la limite de la carte",
        ],
        [
            "tête en mouvement",
            "le gyroscope de la carte a senti un mouvement",
        ],
        [
            "posture changée",
            "la tête s'est inclinée de plus de 12 degrés par rapport au repos",
        ],
        [
            "muscles tendus",
            "activité musculaire (25-45 Hz) sur la moitié des électrodes ou plus",
        ],
        [
            "front ou mâchoire tendus",
            "activité musculaire sur une électrode",
        ],
        [
            "yeux en mouvement",
            "ondes lentes (0,5-6 Hz) typiques des clignements et des mouvements des yeux ; dans la Lanterne, aussi "
            "celles vues seulement par AF7 et AF8",
        ],
        [
            "contact du front dégradé (Lanterne)",
            "le bourdonnement du secteur sur Fz ou FCz a monté de plus de 4 fois par rapport au repos",
        ],
    ], [5.0, 11.6]),
    ("h1", "10. Les données enregistrées"),
    ("h2", "Le journal"),
    ("p", "Le bouton «Journal» de l'écran d'accueil rassemble les parties de la personne qui joue. Les parties "
          "d'essai sans casque et les séances de Souffle de moins d'une minute n'y figurent pas."),
    ("img", "diario.png", "Le journal : les parties une à une, le calendrier du mois et l'évolution"),
    ("ul", [
        "«Parties» montre une partie à la fois, classée par jeu (Temari, Lanterne, Souffle) : date, durée, les "
        "résultats et l'explication de l'écran de fin, le graphique de la récompense manche par manche ou du "
        "pouls. Les flèches, à l'écran ou au clavier, passent à la partie précédente ou suivante. «Rapport "
        "complet» ouvre le rapport détaillé enregistré avec la partie.",
        "Sous le graphique, un champ accueille une note personnelle (par exemple «peu de sommeil», «après le "
        "dîner») : elle s'enregistre avec le bouton, avec Entrée ou en passant à une autre partie, et reste "
        "dans le fichier de la partie.",
        "«Calendrier» montre le mois avec un point coloré pour chaque jeu les jours où tu as joué, et le compte "
        "du mois. Un clic sur un jour liste ses parties ; un clic sur une partie l'ouvre.",
        "«Évolution» aligne les vingt dernières parties d'un jeu : pour Temari et Lanterne la part du temps "
        "avec la récompense, pour Souffle de combien le pouls a changé entre l'écoute et la dernière minute. En "
        "dessous, les notes données avant et après. Une évolution se lit sur beaucoup de parties : une seule "
        "dit peu.",
    ]),
    ("p", "Tout va dans le dossier des données, **Documents\\Ryokan\\dati** si tu n'en as pas choisi un autre, "
          "dans un sous-dossier par personne. Les essais avec le signal simulé ou rejoué vont dans des dossiers "
          "en « -simulate » et ne se mélangent pas aux vraies données. Le bouton « Ouvrir le dossier des données "
          "» des Réglages l'ouvre."),
    ("tab", [
        "Chemin",
        "Contenu",
    ], [
        [
            "<personne>\\ryokan-temari\\AAAA-MM-JJ\\partita_HHMMSS.csv",
            "Signal brut, lignes comme celles de la Knight Board (EEG, accéléromètre, gyroscope, temps, marqueurs)",
        ],
        [
            "…\\partita_HHMMSS.json",
            "Le contexte : montage, électrodes, pince, calibration utilisée, contrôle du contact, niveau, seuils et "
            "leurs ajustements, résultats de chaque manche",
        ],
        [
            "…\\partita_HHMMSS_feedback.csv",
            "Chaque quart de seconde : phase, mesure, seuil, récompense, perturbation et motif, Alpha, Thêta, les "
            "deux parties de l'indice de la Lanterne et l'indice d'engagement",
        ],
        [
            "…\\partita_HHMMSS_rapporto.png et .md",
            "Le rapport : mesure et seuil dans le temps, Alpha de la nuque et du front, bourdonnement du secteur "
            "minute par minute",
        ],
        [
            "<personne>\\ryokan-lanterna\\…",
            "Comme ci-dessus, pour la Lanterne",
        ],
        [
            "<personne>\\ryokan-respiro\\…\\respiro_HHMMSS*",
            "Pouls (_battito.csv), intervalles entre les battements (_rr.csv), EEG s'il y avait le casque, rapport",
        ],
        [
            "<personne>\\ryokan-prova-compiti\\…",
            "Le test des tâches (mode développeur)",
        ],
        [
            "<personne>\\ryokan-contatto\\…",
            "Les contrôles du contact, avec le signal brut",
        ],
        [
            "<personne>\\prova-artefatti\\…",
            "Les calibrations du jour",
        ],
        [
            "<personne>\\taratura_artefatti.json",
            "L'historique des calibrations",
        ],
        [
            "<personne>\\ryokan_progressi.json",
            "Progrès : secondes en couleur, points de broderie, balles finies, clochettes, minutes de respiration, "
            "meilleure respiration, onde habituelle, pouls au début et à la fin de chaque séance",
        ],
    ], [7.4, 9.2]),
    ("p", "**La comparaison front-nuque.** Le rapport du Temari montre à quel point l'Alpha du front (AF7, AF8) "
          "ressemble à celle de la nuque. Si la ressemblance est élevée, une partie de ce qui colore la "
          "balle pourrait venir des yeux plus que de la nuque."),
    ("h1", "11. Essai sans casque et mode développeur"),
    ("p", "**Essayer sans casque.** On ne peut le choisir qu'avec le mode développeur activé (Réglages). Le jeu génère un faux signal avec une onde Alpha et quelques clignements. En "
          "maintenant R, l'esprit simulé se calme (l'Alpha grandit) ; avec F, il se concentre (la Thêta et la "
          "Bêta du front montent) ; avec S, il s'assoupit (la Thêta de la nuque monte). Dans la calibration "
          "simulée, les gestes apparaissent tout seuls à chaque bip ; la touche N les fait « oublier », pour voir "
          "comment le jeu demande de refaire une étape. Cela sert à voir comment fonctionne le jeu, ou à le "
          "montrer. Dans le Souffle, il simule l'EEG (mêmes touches) et choisit de lui-même le pouls « Simulé (essai) », un faux pouls qui suit la lune ; les flèches ↑ et ↓ le font monter ou baisser, et relâchées elles le gardent où il est. On peut aussi utiliser une vraie ceinture. « Simulé (essai) » n'apparaît qu'en mode développeur. En haut, au milieu "
          "de la barre, l'inscription « ESSAI SANS CASQUE » rappelle que le signal est faux ; quand on rejoue un "
          "enregistrement, l'inscription est « REJEU »."),
    ("p", "**Mode développeur.** Il permet de rejouer des enregistrements sauvegardés, d'essayer quelle tâche "
          "mentale fonctionne le mieux pour toi et de vérifier si la récompense suit vraiment l'esprit. Il "
          "s'active dans les Réglages et ajoute :"),
    ("ul", [
        "**Rejouer un enregistrement** : le jeu relit un vrai enregistrement comme s'il était en direct. Dans "
        "les Réglages, « Rejouer » choisit l'enregistrement : chaque clic passe au précédent.",
        "**Test des tâches** : depuis le choix du jeu, cinq blocs de 2 minutes en regardant la lanterne "
        "immobile (repos, mots avec une lettre, choses d'une catégorie, nombres à rebours, de nouveau repos). "
        "Le rapport dit quelle tâche fait le plus monter ton indice de la Lanterne (baisse de l'Alpha de la "
        "nuque et Thêta du front par rapport à la nuque) et, si la différence est nette, un bouton la règle "
        "comme tâche de la Lanterne. Il montre aussi comment ton Alpha bouge avec chaque tâche, et le deuxième "
        "repos dit si le signal a changé pendant le test. Si une grande partie du test a été écartée à cause "
        "des clignements, le rapport le dit : compter et chercher des mots fait cligner davantage, et il vaut "
        "mieux garder le regard immobile sur la lanterne ou fermer à demi les yeux. Un seul test est indicatif "
        ": il vaut mieux le refaire à des jours différents.",
        "**Test d'honnêteté** : dans la partie suivante, la balle suit les récompenses enregistrées d'une "
        "partie précédente, pas ton esprit. À la fin, le jeu demande si la balle te suivait vraiment. Cela sert "
        "à comprendre à quel point on remarque la différence ; la réponse est enregistrée avec la partie.",
    ]),
    ("h1", "12. Problèmes courants"),
    ("tab", [
        "Problème",
        "Ce qu'il faut faire",
    ], [
        [
            "« Je n'arrive pas à connecter la carte »",
            "Carte allumée, câble branché, aucune autre appli ouverte sur le même port (le Visualizer NeuroPawn non "
            "plus). Vérifie le port dans les Réglages : à côté apparaissent ceux qui ont été trouvés. Sous Linux : "
            "permission sur le port série (groupe dialout).",
        ],
        [
            "Beaucoup d'électrodes « ne sent pas les dents » ou « saturé »",
            "Écarte les cheveux sous les pointes, appuie légèrement sur le casque, ajoute du gel ; vérifie la pince "
            "à l'oreille.",
        ],
        [
            "Bourdonnement élevé sur presque toutes les électrodes",
            "Débranche le chargeur du portable, vérifie la pince et les fils dans la carte. Si le contrôle du "
            "contact dit que le bourdonnement est à l'autre fréquence, change « Secteur 50/60 Hz » dans les "
            "Réglages.",
        ],
        [
            "La récompense ne vient presque jamais, ou presque toujours",
            "Dans les premières manches, il est normal que la récompense soit rare : le seuil part de ton repos. "
            "Essaie le niveau Facile, ou Difficile si elle vient toujours. Si beaucoup de passages sont perturbés, "
            "refais la calibration ou le contrôle du contact.",
        ],
        [
            "La ceinture Bluetooth est introuvable",
            "Bluetooth de l'ordinateur activé, ceinture portée et humidifiée, aucune autre appli (ni téléphone) "
            "connectée à la ceinture.",
        ],
        [
            "La ceinture ANT+ est introuvable",
            "Clé insérée avant d'appuyer sur Commencer ; sous Windows, pilote WinUSB installé avec Zadig ; Garmin "
            "Express et Zwift fermés. Si « Access denied » apparaît, un autre programme tient la clé : ferme-le, ou "
            "retire et réinsère la clé.",
        ],
        [
            "La clé ANT+ reçoit peu de battements",
            "Vérifie le canal Wi-Fi : s'il est 10, 11 ou 12, mets le routeur sur un canal entre 1 et 5, utilise le "
            "5 GHz ou coupe le Wi-Fi pendant que tu joues (chapitre 2, Ceinture cardiaque). Garde la clé près de la "
            "ceinture.",
        ],
        [
            "La partie s'arrête : « Le signal s'est interrompu »",
            "Vérifie le câble USB et que la carte est allumée et chargée, puis R pour la reconnecter. La partie "
            "reprend toute seule quand les données reviennent.",
        ],
        [
            "La fenêtre ne s'ouvre pas",
            "Windows : lance « Ryokan (con messaggi).bat » et lis l'erreur, ou %APPDATA%\\Ryokan\\errori.log. macOS : "
            "Ryokan.command. Linux : lance Ryokan.sh depuis un terminal.",
        ],
        [
            "macOS dit que l'application est endommagée",
            "Voir le chapitre 3, macOS : commande xattr.",
        ],
        [
            "Pas de son",
            "Volume dans les Réglages ; les sons d'ambiance peuvent être coupés sans couper les autres.",
        ],
    ], [5.2, 11.4]),
    ("h2", "Signaler un problème ou une idée"),
    ("p", "«Signaler un problème», dans «Comment jouer» et dans «Crédits», prépare les informations techniques "
          "utiles au développeur : version, système, réglages et dernières erreurs du programme, nettoyées des "
          "noms et des dossiers. Le texte se voit en entier avant de sortir du jeu et ne contient aucune donnée "
          "des parties. Il s'ouvre sur GitHub (github.com/ryokan-game/ryokan), où les signalements sont publics "
          "et où il faut un compte, ou dans un e-mail à ryokan@spaceof.info, ou s'enregistre dans un fichier."),
    ("p", "Si le développeur demande les données d'une partie pour comprendre un problème, le Journal propose "
          "«Envoyer au développeur». Le jeu explique ce que contient l'archive, demande le consentement explicite "
          "et prépare un fichier .zip sans nom, notes, dates ni heures ; tu joins toi-même le fichier à un "
          "e-mail. Les enregistrements EEG et du pouls peuvent concerner la santé : les détails sont dans «Notice "
          "sur les données», dans les Crédits. Ne joins jamais de fichiers des parties sur GitHub."),
    ("h1", "13. Licence, crédits et remerciements"),
    ("p", "Ryōkan © 2026 Davide Casciano. Le code est distribué sous la licence [PolyForm Noncommercial "
          "1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) : on peut l'utiliser, l'étudier, le "
          "modifier et le partager à des fins non commerciales (usage personnel, études, recherche, organismes à "
          "but non lucratif), en citant l'auteur. Les textes, traductions, guide et graphismes originaux sont "
          "sous la licence [Creative Commons Attribution - Pas d'utilisation commerciale - Partage dans les mêmes "
          "conditions 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (CC BY-NC-SA 4.0). Un usage "
          "commercial demande l'autorisation de l'auteur. Le code a été écrit et révisé avec l'aide de LLM "
          "(Claude, Anthropic)."),
    ("p", "Ryōkan fonctionne avec la carte **NeuroPawn Knight Board**, conçue par NeuroPawn et son fondateur "
          "**Abdallah Alwan** : [www.neuropawn.tech](https://www.neuropawn.tech/), communauté "
          "[Discord](https://discord.gg/Z4nXJreqXu). Ryōkan est un projet indépendant."),
    ("ul", [
        "Images : calligraphie de Ryōkan Taigu et quatre estampes d'Utagawa Hiroshige, The Metropolitan Museum "
        "of Art, domaine public (CC0).",
        "Sons : Jnn (CC BY 2.1 JP), Membeth (CC0), Glaneur de sons (CC BY 3.0), de Wikimedia Commons.",
        "Polices : Shippori Mincho et Source Sans 3, SIL Open Font License 1.1.",
        "Bibliothèques : BrainFlow (MIT), pygame-ce (LGPL 2.1), NumPy (BSD), Matplotlib (type PSF), Pillow "
        "(MIT-CMU), Bleak (MIT), pySerial (BSD), openant (MIT), pyusb (BSD) et leurs dépendances ; dans la "
        "version portable, aussi Python (PSF).",
        "Poèmes de Ryōkan (domaine public), traduits pour le jeu.",
    ]),
    ("p", "La liste complète, avec auteurs, titres et liens, est dans le fichier CREDITS_FR.md."),
    ("h2", "Contact"),
    ("p", 'Pour les questions, les idées et les problèmes : ryokan@spaceof.info, ou les signalements sur GitHub (github.com/ryokan-game/ryokan) ; depuis le jeu, avec « Signaler un problème » (chapitre 12).'),
    ("h2", "Exemples de littérature de référence"),
    ("rif", "Aftanas, L. I., & Golocheikine, S. A. (2001). Human anterior and frontal midline theta and lower alpha "
            "reflect emotionally positive state and internalized attention: High-resolution EEG investigation of "
            "meditation. *Neuroscience Letters, 310*(1), 57–60. https://doi.org/10.1016/S0304-3940(01)02094-8"),
    ("rif", "Arns, M., Conners, C. K., & Kraemer, H. C. (2013). A decade of EEG theta/beta ratio research in ADHD: A "
            "meta-analysis. *Journal of Attention Disorders, 17*(5), 374–383. https://doi.org/10.1177/1087054712460087"),
    ("rif", "Barry, R. J., Clarke, A. R., Johnstone, S. J., Magee, C. A., & Rushby, J. A. (2007). EEG differences "
            "between eyes-closed and eyes-open resting conditions. *Clinical Neurophysiology, 118*(12), 2765–2773. "
            "https://doi.org/10.1016/j.clinph.2007.07.028"),
    ("rif", "Benedek, M., Schickel, R. J., Jauk, E., Fink, A., & Neubauer, A. C. (2014). Alpha power increases in "
            "right parietal cortex reflects focused internal attention. *Neuropsychologia, 56*, 393–400. "
            "https://doi.org/10.1016/j.neuropsychologia.2014.02.010"),
    ("rif", "Birdee, G., Nelson, K., Wallston, K., Nian, H., Diedrich, A., Paranjape, S., Abraham, R., & Gamboa, A. "
            "(2023). Slow breathing for reducing stress: The effect of extending exhale. *Complementary Therapies "
            "in Medicine, 73*, Article 102937. https://doi.org/10.1016/j.ctim.2023.102937"),
    ("rif", "Braboszcz, C., & Delorme, A. (2011). Lost in thoughts: Neural markers of low alertness during mind "
            "wandering. *NeuroImage, 54*(4), 3040–3047. https://doi.org/10.1016/j.neuroimage.2010.10.008"),
    ("rif", "Brandmeyer, T., & Delorme, A. (2020). Closed-loop frontal midline θ neurofeedback: A novel approach "
            "for training focused-attention meditation. *Frontiers in Human Neuroscience, 14*, Article 246. "
            "https://doi.org/10.3389/fnhum.2020.00246"),
    ("rif", "Buchheit, M. (2014). Monitoring training status with HR measures: Do all roads lead to Rome? *Frontiers in "
            "Physiology, 5*, Article 73. https://doi.org/10.3389/fphys.2014.00073"),
    ("rif", "Donoghue, T., Haller, M., Peterson, E. J., Varma, P., Sebastian, P., Gao, R., Noto, T., Lara, A. H., "
            "Wallis, J. D., Knight, R. T., Shestyuk, A., & Voytek, B. (2020). Parameterizing neural power spectra "
            "into periodic and aperiodic components. *Nature Neuroscience, 23*(12), 1655–1665. "
            "https://doi.org/10.1038/s41593-020-00744-x"),
    ("rif", "Fahimi, F., Guan, C., Goh, W. B., Ang, K. K., Lim, C. G., & Lee, T.-S. (2017). Personalized features "
            "for attention detection in children with attention deficit hyperactivity disorder. In *2017 39th "
            "Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)* (pp. "
            "414–417). IEEE. https://doi.org/10.1109/EMBC.2017.8036850"),
    ("rif", "Foxe, J. J., & Snyder, A. C. (2011). The role of alpha-band brain oscillations as a sensory "
            "suppression mechanism during selective attention. *Frontiers in Psychology, 2*, Article 154. "
            "https://doi.org/10.3389/fpsyg.2011.00154"),
    ("rif", "Goessl, V. C., Curtiss, J. E., & Hofmann, S. G. (2017). The effect of heart rate variability biofeedback "
            "training on stress and anxiety: A meta-analysis. *Psychological Medicine, 47*(15), 2578–2586. "
            "https://doi.org/10.1017/S0033291717001003"),
    ("rif", "Grossman, P., & Taylor, E. W. (2007). Toward understanding respiratory sinus arrhythmia: Relations to "
            "cardiac vagal tone, evolution and biobehavioral functions. *Biological Psychology, 74*(2), 263–285. "
            "https://doi.org/10.1016/j.biopsycho.2005.11.014"),
    ("rif", "Ishii, R., Shinosaki, K., Ukai, S., Inouye, T., Ishihara, T., Yoshimine, T., Hirabuki, N., Asada, H., "
            "Kihara, T., Robinson, S. E., & Takeda, M. (1999). Medial prefrontal cortex generates frontal midline "
            "theta rhythm. *NeuroReport, 10*(4), 675–679. https://doi.org/10.1097/00001756-199903170-00003"),
    ("rif", "Kasamatsu, A., & Hirai, T. (1966). An electroencephalographic study on the Zen meditation (zazen). "
            "*Folia Psychiatrica et Neurologica Japonica, 20*(4), 315–336. "
            "https://doi.org/10.1111/j.1440-1819.1966.tb02646.x"),
    ("rif", "Klimesch, W. (1999). EEG alpha and theta oscillations reflect cognitive and memory performance: A "
            "review and analysis. *Brain Research Reviews, 29*(2–3), 169–195. "
            "https://doi.org/10.1016/S0165-0173(98)00056-3"),
    ("rif", "Kubota, Y., Sato, W., Toichi, M., Murai, T., Okada, T., Hayashi, A., & Sengoku, A. (2001). Frontal "
            "midline theta rhythm is correlated with cardiac autonomic activities during the performance of an "
            "attention demanding meditation procedure. *Cognitive Brain Research, 11*(2), 281–287. "
            "https://doi.org/10.1016/S0926-6410(00)00086-0"),
    ("rif", "Laborde, S., Allen, M. S., Borges, U., Iskra, M., Zammit, N., You, M., Hosang, T., Mosley, E., & "
            "Dosseville, F. (2022). Psychophysiological effects of slow-paced breathing at six cycles per minute "
            "with or without heart rate variability biofeedback. *Psychophysiology, 59*(1), Article e13952. "
            "https://doi.org/10.1111/psyp.13952"),
    ("rif", "Lehrer, P. M., & Gevirtz, R. (2014). Heart rate variability biofeedback: How and why does it work? "
            "*Frontiers in Psychology, 5*, Article 756. https://doi.org/10.3389/fpsyg.2014.00756"),
    ("rif", "Lehrer, P., Kaur, K., Sharma, A., Shah, K., Huseby, R., Bhavsar, J., Sgobba, P., & Zhang, Y. (2020). "
            "Heart rate variability biofeedback improves emotional and physical health and performance: A "
            "systematic review and meta analysis. *Applied Psychophysiology and Biofeedback, 45*(3), 109–129. "
            "https://doi.org/10.1007/s10484-020-09466-z"),
    ("rif", "Lehrer, P. M., Vaschillo, E., & Vaschillo, B. (2000). Resonant frequency biofeedback training to increase "
            "cardiac variability: Rationale and manual for training. *Applied Psychophysiology and Biofeedback, "
            "25*(3), 177–191. https://doi.org/10.1023/A:1009554825745"),
    ("rif", "Lomas, T., Ivtzan, I., & Fu, C. H. Y. (2015). A systematic review of the neurophysiology of mindfulness "
            "on EEG oscillations. *Neuroscience & Biobehavioral Reviews, 57*, 401–410. "
            "https://doi.org/10.1016/j.neubiorev.2015.09.018"),
    ("rif", "Magosso, E., De Crescenzio, F., Ricci, G., Piastra, S., & Ursino, M. (2019). EEG alpha power is "
            "modulated by attentional changes during cognitive tasks and virtual reality immersion. *Computational "
            "Intelligence and Neuroscience, 2019*, Article 7051079. https://doi.org/10.1155/2019/7051079"),
    ("rif", "Meehan, Z. M., & Shaffer, F. (2024). Do longer exhalations increase HRV during slow-paced breathing? "
            "*Applied Psychophysiology and Biofeedback, 49*(3), 407–417. https://doi.org/10.1007/s10484-024-09637-2"),
    ("rif", "Melby-Lervåg, M., Redick, T. S., & Hulme, C. (2016). Working memory training does not improve "
            "performance on measures of intelligence or other measures of \"far transfer\": Evidence from a "
            "meta-analytic review. *Perspectives on Psychological Science, 11*(4), 512–534. "
            "https://doi.org/10.1177/1745691616635612"),
    ("rif", "Mitchell, D. J., McNaughton, N., Flanagan, D., & Kirk, I. J. (2008). Frontal-midline theta from the "
            "perspective of hippocampal \"theta\". *Progress in Neurobiology, 86*(3), 156–185. "
            "https://doi.org/10.1016/j.pneurobio.2008.09.005"),
    ("rif", "Pope, A. T., Bogart, E. H., & Bartolome, D. S. (1995). Biocybernetic system evaluates indices of "
            "operator engagement in automated task. *Biological Psychology, 40*(1–2), 187–195. "
            "https://doi.org/10.1016/0301-0511(95)05116-3"),
    ("rif", "Rodriguez-Larios, J., & Alaerts, K. (2021). EEG alpha–theta dynamics during mind wandering in the "
            "context of breath focus meditation: An experience sampling approach with novice meditation "
            "practitioners. *European Journal of Neuroscience, 53*(6), 1855–1868. https://doi.org/10.1111/ejn.15073"),
    ("rif", "Rodriguez-Larios, J., Bracho Montes de Oca, E. A., & Alaerts, K. (2021). The EEG spectral properties "
            "of meditation and mind wandering differ between experienced meditators and novices. *NeuroImage, 245*, "
            "Article 118669. https://doi.org/10.1016/j.neuroimage.2021.118669"),
    ("rif", "Ros, T., Enriquez-Geppert, S., Zotev, V., Young, K. D., Wood, G., Whitfield-Gabrieli, S., Wan, F., "
            "Vuilleumier, P., Vialatte, F., Van De Ville, D., Todder, D., Surmeli, T., Sulzer, J. S., Strehl, U., "
            "Sterman, M. B., Steiner, N. J., Sorger, B., Soekadar, S. R., Sitaram, R., . . . Thibault, R. T. (2020). "
            "Consensus on the reporting and experimental design of clinical and cognitive-behavioural neurofeedback "
            "studies (CRED-nf checklist). *Brain, 143*(6), 1674–1685. https://doi.org/10.1093/brain/awaa009"),
    ("rif", "Shaffer, F., & Meehan, Z. M. (2020). A practical guide to resonance frequency assessment for heart rate "
            "variability biofeedback. *Frontiers in Neuroscience, 14*, Article 570400. "
            "https://doi.org/10.3389/fnins.2020.570400"),
    ("rif", "Shao, R., Man, I. S. C., & Lee, T. M. C. (2024). The effect of slow-paced breathing on cardiovascular "
            "and emotion functions: A meta-analysis and systematic review. *Mindfulness, 15*(1), 1–18. "
            "https://doi.org/10.1007/s12671-023-02294-2"),
    ("rif", "Simons, D. J., Boot, W. R., Charness, N., Gathercole, S. E., Chabris, C. F., Hambrick, D. Z., & "
            "Stine-Morrow, E. A. L. (2016). Do \"brain-training\" programs work? *Psychological Science in the "
            "Public Interest, 17*(3), 103–186. https://doi.org/10.1177/1529100616661983"),
    ("rif", "Sitaram, R., Ros, T., Stoeckel, L., Haller, S., Scharnowski, F., Lewis-Peacock, J., Weiskopf, N., "
            "Blefari, M. L., Rana, M., Oblak, E., Birbaumer, N., & Sulzer, J. (2017). Closed-loop brain training: The "
            "science of neurofeedback. *Nature Reviews Neuroscience, 18*(2), 86–100. "
            "https://doi.org/10.1038/nrn.2016.164"),
    ("rif", "Smilek, D., Carriere, J. S. A., & Cheyne, J. A. (2010). Out of mind, out of sight: Eye blinking as "
            "indicator and embodiment of mind wandering. *Psychological Science, 21*(6), 786–789. "
            "https://doi.org/10.1177/0956797610368063"),
    ("rif", "Thibault, R. T., & Raz, A. (2017). The psychology of neurofeedback: Clinical intervention even if applied "
            "placebo. *American Psychologist, 72*(7), 679–688. https://doi.org/10.1037/amp0000118"),
    ("rif", "Van Diest, I., Verstappen, K., Aubert, A. E., Widjaja, D., Vansteenwegen, D., & Vlemincx, E. (2014). "
            "Inhalation/exhalation ratio modulates the effect of slow breathing on heart rate variability and "
            "relaxation. *Applied Psychophysiology and Biofeedback, 39*(3–4), 171–180. "
            "https://doi.org/10.1007/s10484-014-9253-x"),
    ("rif", "You, M., Laborde, S., Zammit, N., Iskra, M., Borges, U., & Dosseville, F. (2021). Single slow-paced "
            "breathing session at six cycles per minute: Investigation of dose-response relationship on cardiac "
            "vagal activity. *International Journal of Environmental Research and Public Health, 18*(23), Article "
            "12478. https://doi.org/10.3390/ijerph182312478"),
]
