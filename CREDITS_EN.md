# Ryōkan: credits and licences

**Ryōkan**, © 2026 Davide Casciano. The name comes from the Zen monk and poet Ryōkan Taigu (1758-1831), who played ball with the village children; the ball is a temari, a hand-embroidered ball. The code was written and reviewed with the assistance of LLMs (Claude, Anthropic).

| Part | Licence | File |
|---|---|---|
| Code (`ryokan/*.py`, `strumenti/*.py`) | PolyForm Noncommercial 1.0.0 | `LICENSE.txt` |
| Interface texts (`ryokan/testi/`), translations of the poems, guides and documents, original graphics, menu music | Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0) | `LICENSE-CC-BY-NC-SA-4.0.txt` |
| Third-party resources and libraries | their own licences, listed below | |

The game's graphics (landscape, hut, temari balls, children, moon) are drawn by the code and follow the code's licence; screenshots of them, like the guide, are CC BY-NC-SA 4.0.

Commercial use of the code or the texts requires the author's permission.

## NeuroPawn

Ryōkan works with the **NeuroPawn Knight Board** EEG board (IMU variant), designed by NeuroPawn and its founder **Abdallah Alwan**. Ryōkan is an independent project.

- Website: <https://www.neuropawn.tech/>
- Discord community: <https://discord.gg/Z4nXJreqXu>

## Libraries used by the program

Each one keeps its own licence; Ryōkan's code uses them without modifying them.

| Library | Version in the portable version | Licence | What it is for |
|---|---|---|---|
| [BrainFlow](https://brainflow.org/) | 5.23.0 | MIT | reading the Knight Board |
| [pygame-ce](https://pyga.me/) | 2.5.8 | LGPL 2.1 | window, graphics, sound |
| [NumPy](https://numpy.org/) | 2.5.5 | BSD-3-Clause (0BSD, MIT, Zlib, CC0) | calculations |
| [Matplotlib](https://matplotlib.org/) | 3.11.2 | Matplotlib (PSF) | report charts |
| [Pillow](https://python-pillow.org/) | 13.0.0 | MIT-CMU | images (for Matplotlib) |
| [Bleak](https://github.com/hbldh/bleak) | 3.0.2 | MIT | Bluetooth heart-rate strap |
| pywinrt (`winrt-*`) | 4.2.1 | MIT | Bluetooth on Windows (for Bleak) |
| [pySerial](https://github.com/pyserial/pyserial) | 3.5 | BSD-3-Clause | list of serial ports |
| [openant](https://github.com/Tigge/openant) | 1.3.4 | MIT | ANT+ heart-rate strap |
| [pyusb](https://github.com/pyusb/pyusb) | 1.3.1 | BSD-3-Clause | ANT+ USB stick (for openant) |
| [libusb-package](https://github.com/pyocd/libusb-package) | 1.0.30.1 | Apache 2.0; libusb (LGPL 2.1) | USB library for pyusb |
| contourpy, kiwisolver, cycler, pyparsing, python-dateutil, packaging, fontTools, tzdata |  | BSD, MIT, Apache 2.0 | Matplotlib dependencies |
| Python ([python-build-standalone](https://github.com/astral-sh/python-build-standalone)) | 3.13.9 | PSF; OpenSSL (Apache 2.0), SQLite (public domain), Tcl/Tk (BSD), libffi (MIT) | portable version only |

Components included in the libraries of the portable version (from the official packages, unmodified): in pygame-ce SDL2, SDL2_image, SDL2_mixer, SDL2_ttf (zlib), FreeType (FreeType License), libpng, libjpeg-turbo, libtiff, libwebp, libogg, opus, WavPack (BSD-style licences), PortMidi (MIT-style), libxmp (MIT in recent versions, LGPL in old ones, compatible either way); in NumPy OpenBLAS (BSD-3-Clause); the Microsoft Visual C++ runtime (`msvcp140`, `vcruntime140`), redistributable and treated as a system library.

Of the BrainFlow library the portable version keeps only the three parts the Knight Board needs (`BoardController`, `DataHandler`, `MLModule`): the others serve other boards and some are closed programs of their makers. Whoever installs the command-line version gets the full BrainFlow from PyPI, with its licences.

## Fonts

- **Shippori Mincho**, Fontdasu, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_ShipporiMincho.txt`). Reduced to the characters the game uses, with ō and Ō added, composed from o/O and a macron (`strumenti/prepara_fonti.py`); the modified version stays under OFL 1.1.
- **Source Sans 3**, Adobe, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_SourceSans3.txt`).

## Images

All from The Metropolitan Museum of Art, Open Access, public domain (CC0). Resized; the calligraphy was cut out onto a transparent background.

- Ryōkan Taigu (1758-1831), *Chinese Poem: "There is a bamboo grove around my house"*: `calligrafia.png`
- Utagawa Hiroshige, *Cherry Blossoms at Arashiyama*: `hiroshige_primavera.jpg`
- Utagawa Hiroshige, *Sudden Shower over Shin-Ōhashi Bridge and Atake*: `hiroshige_estate.jpg`
- Utagawa Hiroshige, *Maple Trees at Mama*: `hiroshige_autunno.jpg`
- Utagawa Hiroshige, *Evening Snow at Kanbara*: `hiroshige_inverno.jpg`

## Sounds

From Wikimedia Commons; trimmed, resampled to 22,050 Hz mono; the two ambiences made to loop without clicks. The modified files stay under the original's licence, with the attribution below.

| File in the game | Original | Author | Licence |
|---|---|---|---|
| `campana.ogg` | [Bonsyou5599.ogg](https://commons.wikimedia.org/wiki/File:Bonsyou5599.ogg) | Jnn | CC BY 2.1 JP |
| `usignolo.ogg` | [Uguisu5707.ogg](https://commons.wikimedia.org/wiki/File:Uguisu5707.ogg) | Jnn | CC BY 2.1 JP |
| `campanelli.ogg` | [Windglockenspiel.Koshi.ogg](https://commons.wikimedia.org/wiki/File:Windglockenspiel.Koshi.ogg) | Membeth | CC0 |
| `stagno.ogg` | [Nature sounds ambience in a Dordogne pond.ogg](https://commons.wikimedia.org/wiki/File:Nature_sounds_ambience_in_a_Dordogne_pond.ogg) | Glaneur de sons | CC BY 3.0 |

Wind, plucked notes, continuous tones and beeps are synthesised by the program.

**Menu music** (`musica.ogg`, 87 seconds, looped): composed for Ryōkan and synthesised by `strumenti/componi_musica.py` (guzheng zither with the Karplus-Strong algorithm, xiao flute, drone, pentatonic scale on D), with no external samples; CC BY-NC-SA 4.0.

## Poems

Poems by Ryōkan Taigu (1758-1831), public domain. Rōmaji readings and Italian, English, French and Spanish translations made for this game (CC BY-NC-SA 4.0).

## Examples of reference literature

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

## Notice

Ryōkan is a game and a tool for personal exploration, **not a medical device**, and not a way to learn meditation: it draws on themes of Eastern meditation practices, but EEG studies of the different meditation practices are still in progress, and neurofeedback applied to meditation often risks diverting the practice.
