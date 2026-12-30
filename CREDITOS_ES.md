# Ryōkan: créditos y licencias

**Ryōkan**, © 2026 Davide Casciano. El nombre viene del monje zen y poeta Ryōkan Taigu (1758-1831), que jugaba a la pelota con los niños del pueblo; la pelota es un temari, una pelota bordada a mano. El código se escribió y revisó con la asistencia de LLM (Claude, Anthropic).

| Parte | Licencia | Archivo |
|---|---|---|
| Código (`ryokan/*.py`, `strumenti/*.py`) | PolyForm Noncommercial 1.0.0 | `LICENSE.txt` |
| Textos de la interfaz (`ryokan/testi/`), traducciones de los poemas, guías y documentos, gráficos originales, música de los menús | Creative Commons Atribución - No Comercial - Compartir Igual 4.0 (CC BY-NC-SA 4.0) | `LICENSE-CC-BY-NC-SA-4.0.txt` |
| Recursos y librerías de terceros | sus licencias, indicadas abajo | |

Los gráficos del juego (paisaje, cabaña, pelotas temari, niños, luna) los dibuja el código y siguen la licencia del código; sus capturas de pantalla, como la guía, son CC BY-NC-SA 4.0.

Para un uso comercial del código o de los textos hace falta el permiso del autor.

## NeuroPawn

Ryōkan funciona con la placa EEG **NeuroPawn Knight Board** (variante IMU), ideada por NeuroPawn y su fundador **Abdallah Alwan**. Ryōkan es un proyecto independiente.

- Sitio: <https://www.neuropawn.tech/>
- Comunidad de Discord: <https://discord.gg/Z4nXJreqXu>

## Librerías que usa el programa

Cada una conserva su licencia; el código de Ryōkan las usa sin modificarlas.

| Librería | Versión en la versión portátil | Licencia | Para qué sirve |
|---|---|---|---|
| [BrainFlow](https://brainflow.org/) | 5.23.0 | MIT | lectura de la Knight Board |
| [pygame-ce](https://pyga.me/) | 2.5.8 | LGPL 2.1 | ventana, gráficos, sonidos |
| [NumPy](https://numpy.org/) | 2.5.5 | BSD-3-Clause (0BSD, MIT, Zlib, CC0) | cálculos |
| [Matplotlib](https://matplotlib.org/) | 3.11.2 | Matplotlib (PSF) | gráficos de los informes |
| [Pillow](https://python-pillow.org/) | 13.0.0 | MIT-CMU | imágenes (para Matplotlib) |
| [Bleak](https://github.com/hbldh/bleak) | 3.0.2 | MIT | banda cardiaca Bluetooth |
| pywinrt (`winrt-*`) | 4.2.1 | MIT | Bluetooth en Windows (para Bleak) |
| [pySerial](https://github.com/pyserial/pyserial) | 3.5 | BSD-3-Clause | lista de puertos serie |
| [openant](https://github.com/Tigge/openant) | 1.3.4 | MIT | banda cardiaca ANT+ |
| [pyusb](https://github.com/pyusb/pyusb) | 1.3.1 | BSD-3-Clause | llave USB ANT+ (para openant) |
| [libusb-package](https://github.com/pyocd/libusb-package) | 1.0.30.1 | Apache 2.0; libusb (LGPL 2.1) | librería USB para pyusb |
| contourpy, kiwisolver, cycler, pyparsing, python-dateutil, packaging, fontTools, tzdata |  | BSD, MIT, Apache 2.0 | dependencias de Matplotlib |
| Python ([python-build-standalone](https://github.com/astral-sh/python-build-standalone)) | 3.13.9 | PSF; OpenSSL (Apache 2.0), SQLite (public domain), Tcl/Tk (BSD), libffi (MIT) | solo versión portátil |

Componentes incluidos en las librerías de la versión portátil (de los paquetes oficiales, sin modificar): en pygame-ce SDL2, SDL2_image, SDL2_mixer, SDL2_ttf (zlib), FreeType (FreeType License), libpng, libjpeg-turbo, libtiff, libwebp, libogg, opus, WavPack (licencias tipo BSD), PortMidi (tipo MIT), libxmp (MIT en las versiones recientes, LGPL en las antiguas, compatible en ambos casos); en NumPy OpenBLAS (BSD-3-Clause); el runtime de Microsoft Visual C++ (`msvcp140`, `vcruntime140`), redistribuible y tratado como librería del sistema.

De la librería BrainFlow la versión portátil conserva solo las tres partes que necesita la Knight Board (`BoardController`, `DataHandler`, `MLModule`): las demás sirven para otras placas y algunas son programas cerrados de sus fabricantes. Quien instala la versión de línea de comandos recibe BrainFlow completo desde PyPI, con sus licencias.

## Tipografías

- **Shippori Mincho**, Fontdasu, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_ShipporiMincho.txt`). Reducida a los caracteres que usa el juego, con ō y Ō añadidas, compuestas de o/O y macrón (`strumenti/prepara_fonti.py`); la versión modificada sigue bajo OFL 1.1.
- **Source Sans 3**, Adobe, SIL Open Font License 1.1 (`ryokan/risorse/fonti/OFL_SourceSans3.txt`).

## Imágenes

Todas de The Metropolitan Museum of Art, Open Access, dominio público (CC0). Redimensionadas; la caligrafía se recortó sobre fondo transparente.

- Ryōkan Taigu (1758-1831), *Chinese Poem: "There is a bamboo grove around my house"*: `calligrafia.png`
- Utagawa Hiroshige, *Cherry Blossoms at Arashiyama*: `hiroshige_primavera.jpg`
- Utagawa Hiroshige, *Sudden Shower over Shin-Ōhashi Bridge and Atake*: `hiroshige_estate.jpg`
- Utagawa Hiroshige, *Maple Trees at Mama*: `hiroshige_autunno.jpg`
- Utagawa Hiroshige, *Evening Snow at Kanbara*: `hiroshige_inverno.jpg`

## Sonidos

De Wikimedia Commons; recortados, remuestreados a 22 050 Hz mono; los dos ambientes hechos cíclicos sin chasquidos. Los archivos modificados siguen bajo la licencia del original, con la atribución de abajo.

| Archivo en el juego | Original | Autor | Licencia |
|---|---|---|---|
| `campana.ogg` | [Bonsyou5599.ogg](https://commons.wikimedia.org/wiki/File:Bonsyou5599.ogg) | Jnn | CC BY 2.1 JP |
| `usignolo.ogg` | [Uguisu5707.ogg](https://commons.wikimedia.org/wiki/File:Uguisu5707.ogg) | Jnn | CC BY 2.1 JP |
| `campanelli.ogg` | [Windglockenspiel.Koshi.ogg](https://commons.wikimedia.org/wiki/File:Windglockenspiel.Koshi.ogg) | Membeth | CC0 |
| `stagno.ogg` | [Nature sounds ambience in a Dordogne pond.ogg](https://commons.wikimedia.org/wiki/File:Nature_sounds_ambience_in_a_Dordogne_pond.ogg) | Glaneur de sons | CC BY 3.0 |

El viento, las notas punteadas, los tonos continuos y los pitidos los sintetiza el programa.

**Música de los menús** (`musica.ogg`, 87 segundos en bucle): compuesta para Ryōkan y sintetizada por `strumenti/componi_musica.py` (cítara guzheng con el algoritmo de Karplus-Strong, flauta xiao, bordón, escala pentatónica en re), sin muestras externas; CC BY-NC-SA 4.0.

## Poemas

Poemas de Ryōkan Taigu (1758-1831), dominio público. Lecturas en rōmaji y traducciones italianas, inglesas, francesas y españolas hechas para este juego (CC BY-NC-SA 4.0).

## Ejemplos de literatura de referencia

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

## Advertencia

Ryōkan es un juego y una herramienta de exploración personal, **no un dispositivo médico**, y no sirve para aprender a meditar: se inspira en temas de las prácticas de meditación orientales, pero los estudios de EEG sobre las distintas prácticas meditativas siguen en curso, y el neurofeedback aplicado a la meditación a menudo corre el riesgo de desviar la práctica.
