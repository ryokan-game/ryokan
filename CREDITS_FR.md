# Ryōkan : crédits et licences

**Ryōkan**, © 2026 Davide Casciano. Le nom vient du moine zen et poète Ryōkan Taigu (1758-1831), qui jouait à la balle avec les enfants du village ; la balle est un temari, une balle brodée à la main. Le code a été écrit et relu avec l'assistance de LLM (Claude, Anthropic).

| Partie | Licence | Fichier |
|---|---|---|
| Code (`ryokan/*.py`, `strumenti/*.py`) | PolyForm Noncommercial 1.0.0 | `LICENSE.txt` |
| Textes de l'interface (`ryokan/testi/`), traductions des poèmes, guides et documents, graphisme original, musique des menus | Creative Commons Attribution - Pas d'utilisation commerciale - Partage dans les mêmes conditions 4.0 (CC BY-NC-SA 4.0) | `LICENSE-CC-BY-NC-SA-4.0.txt` |
| Ressources et bibliothèques de tiers | leurs licences, indiquées ci-dessous | |

Le graphisme du jeu (paysage, cabane, balles temari, enfants, lune) est dessiné par le code et suit la licence du code ; ses captures d'écran, comme le guide, sont sous CC BY-NC-SA 4.0.

Un usage commercial du code ou des textes demande l'autorisation de l'auteur.

## NeuroPawn

Ryōkan fonctionne avec la carte EEG **NeuroPawn Knight Board** (variante IMU), conçue par NeuroPawn et son fondateur **Abdallah Alwan**. Ryōkan est un projet indépendant.

- Site: <https://www.neuropawn.tech/>
- Communauté Discord: <https://discord.gg/Z4nXJreqXu>

## Bibliothèques utilisées par le programme

Chacune garde sa propre licence ; le code de Ryōkan les utilise sans les modifier.

| Bibliothèque | Version dans la version portable | Licence | À quoi elle sert |
|---|---|---|---|
| [BrainFlow](https://brainflow.org/) | 5.23.0 | MIT | lecture de la Knight Board |
| [pygame-ce](https://pyga.me/) | 2.5.8 | LGPL 2.1 | fenêtre, graphisme, sons |
| [NumPy](https://numpy.org/) | 2.5.5 | BSD-3-Clause (0BSD, MIT, Zlib, CC0) | calculs |
| [Matplotlib](https://matplotlib.org/) | 3.11.2 | Matplotlib (PSF) | graphiques des rapports |
| [Pillow](https://python-pillow.org/) | 13.0.0 | MIT-CMU | images (pour Matplotlib) |
| [Bleak](https://github.com/hbldh/bleak) | 3.0.2 | MIT | ceinture cardiaque Bluetooth |
| pywinrt (`winrt-*`) | 4.2.1 | MIT | Bluetooth sous Windows (pour Bleak) |
| [pySerial](https://github.com/pyserial/pyserial) | 3.5 | BSD-3-Clause | liste des ports série |
| [openant](https://github.com/Tigge/openant) | 1.3.4 | MIT | ceinture cardiaque ANT+ |
| [pyusb](https://github.com/pyusb/pyusb) | 1.3.1 | BSD-3-Clause | clé USB ANT+ (pour openant) |
| [libusb-package](https://github.com/pyocd/libusb-package) | 1.0.30.1 | Apache 2.0; libusb (LGPL 2.1) | bibliothèque USB pour pyusb |
| contourpy, kiwisolver, cycler, pyparsing, python-dateutil, packaging, fontTools, tzdata |  | BSD, MIT, Apache 2.0 | dépendances de Matplotlib |
| Python ([python-build-standalone](https://github.com/astral-sh/python-build-standalone)) | 3.13.9 | PSF; OpenSSL (Apache 2.0), SQLite (public domain), Tcl/Tk (BSD), libffi (MIT) | version portable seulement |

Composants inclus dans les bibliothèques de la version portable (paquets officiels, non modifiés) : dans pygame-ce SDL2, SDL2_image, SDL2_mixer, SDL2_ttf (zlib), FreeType (FreeType License), libpng, libjpeg-turbo, libtiff, libwebp, libogg, opus, WavPack (licences de type BSD), PortMidi (type MIT), libxmp (MIT dans les versions récentes, LGPL dans les anciennes, compatible dans les deux cas) ; dans NumPy OpenBLAS (BSD-3-Clause) ; le runtime Microsoft Visual C++ (`msvcp140`, `vcruntime140`), redistribuable et traité comme bibliothèque système.

De la bibliothèque BrainFlow, la version portable ne garde que les trois parties utiles à la Knight Board (`BoardController`, `DataHandler`, `MLModule`) : les autres servent à d'autres cartes et certaines sont des programmes fermés de leurs fabricants. Qui installe la version en ligne de commande reçoit BrainFlow complet depuis PyPI, avec ses licences.

## Polices

- **Shippori Mincho**, Fontdasu, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_ShipporiMincho.txt`). Réduite aux caractères utilisés par le jeu, avec l'ajout de ō et Ō composés de o/O et d'un macron (`strumenti/prepara_fonti.py`) ; la version modifiée reste sous OFL 1.1.
- **Source Sans 3**, Adobe, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_SourceSans3.txt`).

## Images

Toutes issues du Metropolitan Museum of Art, Open Access, domaine public (CC0). Redimensionnées ; la calligraphie a été détourée sur fond transparent.

- Ryōkan Taigu (1758-1831), *Chinese Poem: "There is a bamboo grove around my house"*: `calligrafia.png`
- Utagawa Hiroshige, *Cherry Blossoms at Arashiyama*: `hiroshige_primavera.jpg`
- Utagawa Hiroshige, *Sudden Shower over Shin-Ōhashi Bridge and Atake*: `hiroshige_estate.jpg`
- Utagawa Hiroshige, *Maple Trees at Mama*: `hiroshige_autunno.jpg`
- Utagawa Hiroshige, *Evening Snow at Kanbara*: `hiroshige_inverno.jpg`

## Sons

De Wikimedia Commons ; coupés, rééchantillonnés à 22 050 Hz mono ; les deux ambiances rendues cycliques sans clic. Les fichiers modifiés restent sous la licence de l'original, avec l'attribution ci-dessous.

| Fichier dans le jeu | Original | Auteur | Licence |
|---|---|---|---|
| `campana.ogg` | [Bonsyou5599.ogg](https://commons.wikimedia.org/wiki/File:Bonsyou5599.ogg) | Jnn | CC BY 2.1 JP |
| `usignolo.ogg` | [Uguisu5707.ogg](https://commons.wikimedia.org/wiki/File:Uguisu5707.ogg) | Jnn | CC BY 2.1 JP |
| `campanelli.ogg` | [Windglockenspiel.Koshi.ogg](https://commons.wikimedia.org/wiki/File:Windglockenspiel.Koshi.ogg) | Membeth | CC0 |
| `stagno.ogg` | [Nature sounds ambience in a Dordogne pond.ogg](https://commons.wikimedia.org/wiki/File:Nature_sounds_ambience_in_a_Dordogne_pond.ogg) | Glaneur de sons | CC BY 3.0 |

Le vent, les notes pincées, les sons continus et les bips sont synthétisés par le programme.

**Musique des menus** (`musica.ogg`, 87 secondes en boucle) : composée pour Ryōkan et synthétisée par `strumenti/componi_musica.py` (cithare guzheng avec l'algorithme de Karplus-Strong, flûte xiao, bourdon, gamme pentatonique sur ré), sans échantillons externes ; CC BY-NC-SA 4.0.

## Poèmes

Poèmes de Ryōkan Taigu (1758-1831), domaine public. Lectures en rōmaji et traductions italiennes, anglaises, françaises et espagnoles faites pour ce jeu (CC BY-NC-SA 4.0).

## Exemples de littérature de référence

- Aftanas, L. I., & Golocheikine, S. A. (2001). Human anterior and frontal midline theta and lower alpha reflect emotionally positive state and internalized attention: High-resolution EEG investigation of meditation. Neuroscience Letters, 310(1), 57–60. https://doi.org/10.1016/S0304-3940(01)02094-8
- Benedek, M., Schickel, R. J., Jauk, E., Fink, A., & Neubauer, A. C. (2014). Alpha power increases in right parietal cortex reflects focused internal attention. Neuropsychologia, 56, 393–400. https://doi.org/10.1016/j.neuropsychologia.2014.02.010
- Birdee, G., Nelson, K., Wallston, K., Nian, H., Diedrich, A., Paranjape, S., Abraham, R., & Gamboa, A. (2023). Slow breathing for reducing stress: The effect of extending exhale. Complementary Therapies in Medicine, 73, Article 102937. https://doi.org/10.1016/j.ctim.2023.102937
- Braboszcz, C., & Delorme, A. (2011). Lost in thoughts: Neural markers of low alertness during mind wandering. NeuroImage, 54(4), 3040–3047. https://doi.org/10.1016/j.neuroimage.2010.10.008
- Brandmeyer, T., & Delorme, A. (2020). Closed-loop frontal midline θ neurofeedback: A novel approach for training focused-attention meditation. Frontiers in Human Neuroscience, 14, Article 246. https://doi.org/10.3389/fnhum.2020.00246
- Comsa, I. M., Bekinschtein, T. A., & Chennu, S. (2019). Transient topographical dynamics of the electroencephalogram predict brain connectivity and behavioural responsiveness during drowsiness. Brain Topography, 32, 315–331. https://doi.org/10.1007/s10548-018-0689-9
- Corcoran, A. W., Alday, P. M., Schlesewsky, M., & Bornkessel-Schlesewsky, I. (2018). Toward a reliable, automated method of individual alpha frequency (IAF) quantification. Psychophysiology, 55(7), e13064. https://doi.org/10.1111/psyp.13064
- Duda, A. T., Clarke, A. R., & Barry, R. J. (2025). Differential effects of mindfulness meditation and paced breathing on neural oscillations and arousal. Mindfulness, 16, 2683–2698. https://doi.org/10.1007/s12671-025-02660-2
- Fahimi, F., Guan, C., Goh, W. B., Ang, K. K., Lim, C. G., & Lee, T.-S. (2017). Personalized features for attention detection in children with attention deficit hyperactivity disorder. In 2017 39th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC) (pp. 414–417). IEEE. https://doi.org/10.1109/EMBC.2017.8036850
- Foxe, J. J., & Snyder, A. C. (2011). The role of alpha-band brain oscillations as a sensory suppression mechanism during selective attention. Frontiers in Psychology, 2, Article 154. https://doi.org/10.3389/fpsyg.2011.00154
- Heck, D. H., McAfee, S. S., Liu, Y., Babajani-Feremi, A., Rezaie, R., Freeman, W. J., Wheless, J. W., Papanicolaou, A. C., Ruszinkó, M., Sokolov, Y., & Kozma, R. (2017). Breathing as a fundamental rhythm of brain function. Frontiers in Neural Circuits, 10, Article 115. https://doi.org/10.3389/fncir.2016.00115
- Ishii, R., Shinosaki, K., Ukai, S., Inouye, T., Ishihara, T., Yoshimine, T., Hirabuki, N., Asada, H., Kihara, T., Robinson, S. E., & Takeda, M. (1999). Medial prefrontal cortex generates frontal midline theta rhythm. NeuroReport, 10(4), 675–679. https://doi.org/10.1097/00001756-199903170-00003
- Kasamatsu, A., & Hirai, T. (1966). An electroencephalographic study on the Zen meditation (zazen). Folia Psychiatrica et Neurologica Japonica, 20(4), 315–336. https://doi.org/10.1111/j.1440-1819.1966.tb02646.x
- Klimesch, W. (1999). EEG alpha and theta oscillations reflect cognitive and memory performance: A review and analysis. Brain Research Reviews, 29(2–3), 169–195. https://doi.org/10.1016/S0165-0173(98)00056-3
- Kluger, D. S., Balestrieri, E., Busch, N. A., & Gross, J. (2021). Respiration aligns perception with neural excitability. eLife, 10, e70907. https://doi.org/10.7554/eLife.70907
- Kubota, Y., Sato, W., Toichi, M., Murai, T., Okada, T., Hayashi, A., & Sengoku, A. (2001). Frontal midline theta rhythm is correlated with cardiac autonomic activities during the performance of an attention demanding meditation procedure. Cognitive Brain Research, 11(2), 281–287. https://doi.org/10.1016/S0926-6410(00)00086-0
- Laborde, S., Allen, M. S., Borges, U., Iskra, M., Zammit, N., You, M., Hosang, T., Mosley, E., & Dosseville, F. (2022). Psychophysiological effects of slow-paced breathing at six cycles per minute with or without heart rate variability biofeedback. Psychophysiology, 59(1), Article e13952. https://doi.org/10.1111/psyp.13952
- Lehrer, P. M., & Gevirtz, R. (2014). Heart rate variability biofeedback: How and why does it work? Frontiers in Psychology, 5, Article 756. https://doi.org/10.3389/fpsyg.2014.00756
- Lehrer, P., Kaur, K., Sharma, A., Shah, K., Huseby, R., Bhavsar, J., Sgobba, P., & Zhang, Y. (2020). Heart rate variability biofeedback improves emotional and physical health and performance: A systematic review and meta analysis. Applied Psychophysiology and Biofeedback, 45(3), 109–129. https://doi.org/10.1007/s10484-020-09466-z
- Lomas, T., Ivtzan, I., & Fu, C. H. Y. (2015). A systematic review of the neurophysiology of mindfulness on EEG oscillations. Neuroscience & Biobehavioral Reviews, 57, 401–410. https://doi.org/10.1016/j.neubiorev.2015.09.018
- Magosso, E., De Crescenzio, F., Ricci, G., Piastra, S., & Ursino, M. (2019). EEG alpha power is modulated by attentional changes during cognitive tasks and virtual reality immersion. Computational Intelligence and Neuroscience, 2019, Article 7051079. https://doi.org/10.1155/2019/7051079
- Melby-Lervåg, M., Redick, T. S., & Hulme, C. (2016). Working memory training does not improve performance on measures of intelligence or other measures of "far transfer": Evidence from a meta-analytic review. Perspectives on Psychological Science, 11(4), 512–534. https://doi.org/10.1177/1745691616635612
- Pope, A. T., Bogart, E. H., & Bartolome, D. S. (1995). Biocybernetic system evaluates indices of operator engagement in automated task. Biological Psychology, 40(1–2), 187–195. https://doi.org/10.1016/0301-0511(95)05116-3
- Rodriguez-Larios, J., & Alaerts, K. (2021). EEG alpha–theta dynamics during mind wandering in the context of breath focus meditation: An experience sampling approach with novice meditation practitioners. European Journal of Neuroscience, 53(6), 1855–1868. https://doi.org/10.1111/ejn.15073
- Rodriguez-Larios, J., Bracho Montes de Oca, E. A., & Alaerts, K. (2021). The EEG spectral properties of meditation and mind wandering differ between experienced meditators and novices. NeuroImage, 245, Article 118669. https://doi.org/10.1016/j.neuroimage.2021.118669
- Schell, J. (2020). The art of game design: A book of lenses (3rd ed.). CRC Press.
- Simons, D. J., Boot, W. R., Charness, N., Gathercole, S. E., Chabris, C. F., Hambrick, D. Z., & Stine-Morrow, E. A. L. (2016). Do "brain-training" programs work? Psychological Science in the Public Interest, 17(3), 103–186. https://doi.org/10.1177/1529100616661983
- Sitaram, R., Ros, T., Stoeckel, L., Haller, S., Scharnowski, F., Lewis-Peacock, J., Weiskopf, N., Blefari, M. L., Rana, M., Oblak, E., Birbaumer, N., & Sulzer, J. (2017). Closed-loop brain training: The science of neurofeedback. Nature Reviews Neuroscience, 18(2), 86–100. https://doi.org/10.1038/nrn.2016.164
- Strijkstra, A. M., Beersma, D. G. M., Drayer, B., Halbesma, N., & Daan, S. (2003). Subjective sleepiness correlates negatively with global alpha (8–12 Hz) and positively with central frontal theta (4–8 Hz) frequencies in the human resting awake electroencephalogram. Neuroscience Letters, 340(1), 17–20. https://doi.org/10.1016/S0304-3940(03)00033-8
- Van Diest, I., Verstappen, K., Aubert, A. E., Widjaja, D., Vansteenwegen, D., & Vlemincx, E. (2014). Inhalation/exhalation ratio modulates the effect of slow breathing on heart rate variability and relaxation. Applied Psychophysiology and Biofeedback, 39(3–4), 171–180. https://doi.org/10.1007/s10484-014-9253-x
- Zaccaro, A., Piarulli, A., Laurino, M., Garbella, E., Menicucci, D., Neri, B., & Gemignani, A. (2018). How breath-control can change your life: A systematic review on psycho-physiological correlates of slow breathing. Frontiers in Human Neuroscience, 12, Article 353. https://doi.org/10.3389/fnhum.2018.00353

## Avertissement

Ryōkan est un jeu et un outil d'exploration personnelle, **pas un dispositif médical**, et il ne sert pas à apprendre à méditer : il s'inspire des thèmes des pratiques de méditation orientales, mais les études EEG sur les différentes pratiques méditatives sont encore en cours, et le neurofeedback appliqué à la méditation risque souvent de dévier la pratique.
