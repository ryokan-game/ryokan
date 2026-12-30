# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: CC-BY-NC-SA-4.0
"""Contenuto della guida italiana (vedi strumenti/guida_docx.py)."""

TITOLO = "Ryōkan"
SOTTOTITOLO = "Guida di installazione e d'uso, versione 1.3.0"
PAGINA = "pagina"
RIGHE_FRONTESPIZIO = [
    "Giochi di quiete e di attenzione con la mente e col cuore, nel villaggio del monaco Ryōkan. Per la scheda EEG NeuroPawn Knight Board e una fascia cardiaca da petto.",
    "Davide Casciano, dicembre 2026. Codice: PolyForm Noncommercial 1.0.0; testi e guida: CC BY-NC-SA 4.0.",
    "Funziona con NeuroPawn Knight Board: [neuropawn.tech](https://www.neuropawn.tech/) · comunità Discord: "
    "[discord.gg/Z4nXJreqXu](https://discord.gg/Z4nXJreqXu)",
]
FOTO_FRONTESPIZIO = "01_titolo.png"
INDICE_TITOLO = "Indice"
INDICE_AGGIORNA = "Clic destro qui e «Aggiorna campo» per vedere l'indice."

BLOCCHI = [
    ("h1", "1. Che cos'è Ryōkan"),
    ("p", "Ryōkan legge l'attività elettrica del cervello (l'**EEG**, elettroencefalogramma) con la scheda "
          "NeuroPawn Knight Board e la trasforma in un gioco. È un **neurofeedback**: vedi e senti, momento per "
          "momento, una misura del tuo cervello, e impari per prova ed errore a spostarla nella direzione che il "
          "gioco premia. Il gioco Respiro è invece un **biofeedback**: la stessa cosa con un segnale del corpo, "
          "il battito del cuore."),
    ("p", "Il nome viene da Ryōkan Taigu (1758-1831), monaco zen e poeta giapponese che nelle sue poesie racconta "
          "di giocare a palla con i bambini del villaggio. La palla è un **temari**, una palla ricamata a mano, "
          "da cui prende il nome il primo gioco. I giochi sono tre:"),
    ("ul", [
        "**Temari (quiete).** Allena uno stato di quiete vigile. La palla ricamata si colora quando cresce l'Alfa "
        "della nuca, un'onda che di solito aumenta quando la mente si quieta. Il tempo a colori ricama un fiore "
        "sulla palla: le palle finite formano una collezione.",
        "**Lanterna (concentrazione).** Allena la capacità di tenere la mente su un compito. Una lanterna di "
        "carta sta ferma al centro: finché la mente resta su un piccolo compito silenzioso la fiamma si alza, e "
        "ogni tratto di buona luce suona una campanella.",
        "**Respiro.** Aiuta a calmarsi con il respiro. Una luna si apre e si chiude con il ritmo del respiro. "
        "Con una fascia cardiaca il gioco premia i respiri in cui il battito sale e scende ampio e regolare "
        "insieme al respiro, e cerca il respiro che allarga di più quest'onda. Il casco non serve.",
    ]),
    ("nota", "**Avvertenza.** Ryōkan è un gioco e uno strumento di esplorazione personale, non un dispositivo "
             "medico: non diagnostica e non cura. Si ispira ai temi delle pratiche di meditazione orientali, ma non "
             "insegna a meditare: gli studi EEG sulle diverse pratiche meditative sono ancora in corso, e il "
             "neurofeedback applicato alla meditazione può deviare la pratica. Insegna a riconoscere e ritrovare uno "
             "stato; gli studi non mostrano che giochi come questi migliorino attenzione o intelligenza nella vita "
             "di tutti i giorni (Melby-Lervåg et al., 2016; Simons et al., 2016)."),
    ("h2", "Parole che tornano spesso"),
    ("tab", [
        "Parola",
        "Che cosa vuol dire, in parole semplici",
    ], [
        [
            "Alfa",
            "Onda del cervello di circa 8-12 oscillazioni al secondo (hertz, Hz). Di solito è più forte sulla nuca "
            "quando si è rilassati e lo sguardo è morbido; si abbassa con l'attenzione rivolta fuori.",
        ],
        [
            "Theta",
            "Onda più lenta, 4-8 Hz. Sulla fronte, al centro, sale con lo sforzo mentale; su tutta la testa, "
            "soprattutto dietro, sale con la sonnolenza e con la mente che vaga.",
        ],
        [
            "Beta",
            "Onde più rapide, qui 13-22 Hz, legate all'attività e allo sforzo mentale.",
        ],
        [
            "Indice di impegno",
            "Il rapporto fra la Beta e la somma di Alfa e Theta al centro della testa (Cz e Fz). Negli studi sale "
            "quando la mente lavora su un compito; il gioco lo registra soltanto (capitolo 8).",
        ],
        [
            "µV (microvolt)",
            "Milionesimi di volt: l'unità con cui si misura il segnale degli elettrodi.",
        ],
        [
            "Soglia",
            "Il valore che la misura deve superare per avere il premio. Il gioco la sceglie dal tuo riposo e la "
            "alza un poco a ogni ripresa (capitolo 6).",
        ],
        [
            "Artefatto o disturbo",
            "Segnale che non viene dal cervello: ammiccamenti, mascella, movimenti della testa, un elettrodo che si "
            "stacca. Nei tratti disturbati non c'è premio.",
        ],
        [
            "Taratura del giorno",
            "Pochi gesti guidati (ammiccare, deglutire…) con cui il gioco impara come appaiono oggi i disturbi nel "
            "tuo segnale.",
        ],
        [
            "Ripresa",
            "Un tratto di gioco di qualche minuto. Una partita ha di solito 3 riprese con una pausa fra l'una e "
            "l'altra.",
        ],
        [
            "Ronzio di rete",
            "Il disturbo della corrente elettrica di casa, a 50 Hz in Europa e a 60 Hz in Nord America. Se cresce "
            "su un elettrodo, quel contatto sta peggiorando.",
        ],
        [
            "Onda del battito",
            "Di quanto il battito sale inspirando e scende espirando, in battiti al minuto (per esempio da 60 a 70 "
            "e ritorno: onda 10). Spiegata nel capitolo 7, Respiro.",
        ],
        [
            "HRV",
            "Variabilità del battito: quanto il tempo fra un battito e l'altro cambia.",
        ],
        [
            "Picco Alfa",
            "La frequenza a cui la tua Alfa è più forte, di solito fra 8 e 12 Hz. Il gioco costruisce le bande "
            "attorno a questo picco.",
        ],
        [
            "Deviazione standard, z",
            "La deviazione standard dice quanto i valori del riposo si allontanano di solito dalla media; z dice di "
            "quante deviazioni standard un valore sta sopra o sotto la media del riposo.",
        ],
        [
            "Quantile",
            "Il valore sotto cui cade una certa quota dei momenti del riposo: il quantile 0,70 è più alto del 70% di "
            "quei momenti.",
        ],
        [
            "RSA",
            "Aritmia sinusale respiratoria: il battito che sale inspirando e scende espirando. È l'onda del battito.",
        ],
        [
            "Risonanza",
            "Il ritmo di respiro, negli adulti di solito fra 4,5 e 6,5 al minuto, a cui l'onda del battito diventa "
            "più ampia.",
        ],
        [
            "RMSSD",
            "Misura della variabilità fra un battito e il successivo, in millisecondi, legata all'azione del nervo "
            "vago. Si calcola solo con le fasce che mandano gli intervalli veri.",
        ],
    ], [4.0, 12.6]),
    ("h1", "2. Che cosa serve"),
    ("h2", "Computer"),
    ("ul", [
        "**Sistema**: Windows 10 o 11 a 64 bit, Linux a 64 bit (x86_64) o macOS (chip Apple o Intel). Per "
        "ognuno c'è una versione portatile, che non chiede di installare nulla (capitolo 3); le versioni per "
        "Windows e Linux sono state provate, quella per macOS no. Con Python 3.10 o più recente il gioco si "
        "avvia anche dalla riga di comando (capitolo 4).",
        "**Porte**: una porta USB per la scheda (il cavo in dotazione è USB-C da entrambi i lati; per una porta "
        "USB-A serve un adattatore o un cavo adatto, purché trasmetta dati e non solo corrente). Per la fascia "
        "cardiaca: il Bluetooth 4.0 o più recente (Bluetooth Low Energy), che quasi tutti i portatili recenti "
        "hanno, oppure una seconda porta USB per una chiavetta ANT+.",
        "**Schermo**: da 800×600 in su; la misura di riferimento è 1366×768, e il gioco è stato provato fino al "
        "4K.",
        "**Sicurezza**: secondo la documentazione NeuroPawn la scheda non va collegata ad apparecchi attaccati "
        "alla presa di corrente mentre gli elettrodi sono sulla testa. Con un portatile: staccare il caricatore "
        "durante il gioco.",
    ]),
    ("h2", "Scheda e casco NeuroPawn"),
    ("p", "Fonti: documentazione ufficiale (docs.neuropawn.tech) e sito del produttore (neuropawn.tech)."),
    ("ul", [
        "**Scheda NeuroPawn Knight Board, variante IMU**: 8 canali EEG e un sensore di movimento a 9 assi "
        "(accelerometro, giroscopio, magnetometro) sulla scheda. Il gioco usa accelerometro e giroscopio per "
        "riconoscere i movimenti della testa. La Knight Board senza IMU non è prevista. Sul sito la variante "
        "IMU è venduta come prodotto a sé: chi compra il kit deve controllare di avere quella.",
        "**Casco rigido NeuroPawn**, costruito sul sistema 10-10, in tre taglie secondo la circonferenza della "
        "testa: piccola 48-52 cm, media 52-58, grande 58-64. È rigido, quindi le posizioni restano le stesse da "
        "una volta all'altra.",
        "**Elettrodi**: fino a 8. Il kit «Biopotential» contiene 8 elettrodi secchi a punta (attraversano i "
        "capelli e si usano a secco), 4 elettrodi «comfort» che non registrano e servono a bilanciare il casco "
        "(nelle posizioni C5, F5, C6 e F6), pasta conduttiva, una pinza per il lobo dell'orecchio e il cavo "
        "USB-C. In alternativa si possono usare le punte con una goccia di gel, o le coppette dorate (vendute a "
        "parte) con pasta o gel; gli elettrodi vanno puliti dopo, perché il gel seccato rovina il rivestimento.",
        "**Pinza al lobo**: è il riferimento comune (ingresso COMM della scheda). Nel gioco si indica su quale "
        "orecchio è messa.",
    ]),
    ("foto2", [
        ("casco_1.jpg", "Il casco montato, visto dall'alto: la scheda sopra la testa, i fili verso gli elettrodi, la fascia "
         "sotto il mento e la pinza per il lobo."),
        ("casco_3.jpg", "La scheda fissata sopra il casco, con i fili colorati che scendono agli elettrodi."),
    ]),
    ("foto2", [
        ("casco_4.jpg", "Il casco visto di lato: le punte degli elettrodi sporgono all'interno del guscio."),
        ("casco_2.jpg", "Il casco con la fascia sotto il mento; a destra i fili che vanno alla scheda."),
    ]),
    ("h2", "Le posizioni del casco"),
    ("tab", [
        "Canale della scheda",
        "Posizione",
        "A che cosa serve",
    ], [
        [
            "1, 2, 3",
            "O1, O2, Pz (nuca)",
            "L'Alfa che colora la palla; nella Lanterna l'Alfa che deve scendere e la Theta di confronto",
        ],
        [
            "5, 8",
            "Fz, FCz (fronte, al centro)",
            "La Theta della fronte, una delle due parti dell'indice della Lanterna",
        ],
        [
            "4",
            "Cz (centro della testa)",
            "Muscoli tesi; registra l'indice di impegno, che non entra nel premio",
        ],
        [
            "6, 7",
            "AF7, AF8 (sopra gli occhi)",
            "Sentinelle degli ammiccamenti e dei movimenti degli occhi",
        ],
        [
            "-",
            "C5, F5, C6, F6",
            "Elettrodi «comfort»: reggono il casco e non registrano",
        ],
    ], [3.6, 5.0, 8.0]),
    ("img", "04_casco.png", "La schermata «Il casco»: in rosso le posizioni della nuca che colorano la palla, in grigio chiaro i "
            "cuscinetti comfort."),
    ("h2", "Quali elettrodi servono e perché"),
    ("p", "Durante il gioco gli elettrodi montati vengono registrati e salvati tutti, anche se non hanno lo "
          "stesso peso. Nel Temari il premio viene dalla nuca; nella Lanterna dalla nuca, dove l'Alfa deve "
          "scendere, e dalla fronte (Fz, FCz) confrontata con la nuca. Gli altri canali servono a riconoscere i "
          "disturbi, ai rapporti e a ricerche future che potresti voler svolgere sui tuoi dati. Il Respiro non "
          "usa nessun elettrodo."),
    ("tab", [
        "Elettrodo",
        "Durante il gioco",
        "Se non è montato",
    ], [
        [
            "O1, O2, Pz (nuca)",
            "Indispensabili nei due giochi EEG. Nel Temari la loro Alfa colora la palla e il rapporto Theta/Alfa "
            "segnala la sonnolenza; nella Lanterna la loro Alfa è una delle due parti dell'indice, e la loro Theta è "
            "il termine di confronto della fronte e il freno per la sonnolenza.",
            "Non si possono togliere.",
        ],
        [
            "Fz, FCz (fronte, al centro)",
            "Indispensabili nella Lanterna: danno la Theta frontale, una delle due parti dell'indice, e il loro "
            "ronzio di rete controlla il contatto. Nel Temari contano solo per i muscoli tesi.",
            "Non si possono togliere.",
        ],
        [
            "Cz (centro)",
            "Riconosce i muscoli tesi; registra l'indice di impegno, che non entra nel premio.",
            "Si può togliere.",
        ],
        [
            "AF7, AF8 (sopra gli occhi)",
            "Nella Lanterna fanno da sentinelle degli ammiccamenti: sopra gli occhi un ammiccamento è molto più "
            "grande che su Fz e FCz, dove potrebbe sfuggire e sporcare la Theta. Riconoscono anche i muscoli della "
            "fronte.",
            "Si possono togliere: i giochi funzionano, ma nella Lanterna gli ammiccamenti piccoli possono passare "
            "inosservati.",
        ],
        [
            "Giroscopio e accelerometro della scheda",
            "Fermano il premio se la testa si muove o la postura cambia.",
            "Sono dentro la scheda: restano sempre attivi.",
        ],
        [
            "Fascia cardiaca",
            "Solo nel gioco Respiro, dove il casco non serve.",
            "Il Respiro si fa con la sola luna, senza ascolto e senza premio.",
        ],
    ], [3.6, 8.2, 4.8]),
    ("p", "Gli elettrodi che non si montano si segnano nella schermata «Il casco» con un clic in più sul tipo di "
          "elettrodo: dopo «secco», «gel» e «coppetta d'oro» viene «non montato», disegnato con un cerchio "
          "tratteggiato. Si può fare solo per Cz, AF7 e AF8, perché nessun gioco dipende soltanto da loro. Un "
          "canale non montato non viene acceso sulla scheda e non entra nelle misure; il suo interruttore sulla "
          "scheda va girato verso i pin. La taratura del giorno vale solo con gli stessi elettrodi: se ne togli "
          "uno, il gioco chiede una taratura nuova."),
    ("img", "04b_casco_lanterna_af8_tolto.png", "«Il casco» per la Lanterna, con AF8 segnato come non montato (cerchio tratteggiato). In rosso le "
            "posizioni che accendono la lanterna."),
    ("h2", "Fascia cardiaca"),
    ("p", "Serve per il biofeedback del Respiro. Senza fascia il Respiro si può fare lo stesso: la luna guida il "
          "respiro nello stesso modo, ma senza ascolto del battito e senza premio. Il gioco legge due tipi di "
          "fascia."),
    ("ul", [
        "**Bluetooth**: qualsiasi fascia toracica o sensore che trasmetta il battito con il servizio standard "
        "Bluetooth «Heart Rate» (Bluetooth Low Energy). Il gioco si collega da solo alla prima che trova; le "
        "altre app o i telefoni collegati alla fascia vanno scollegati prima.",
        "**ANT+**: le fasce che trasmettono in ANT+, il sistema radio usato da molti apparecchi sportivi, "
        "attraverso una chiavetta USB ANT+ (Garmin USB-m, Garmin USB2, CooSpo, CYCPLUS, Anself e simili). Con "
        "una chiavetta che riceve bene arrivano circa quattro messaggi al secondo. Gli intervalli veri fra un "
        "battito e l'altro dipendono dalla fascia, non dal collegamento: le fasce che li misurano li mandano "
        "sia in ANT+ sia in Bluetooth. Il supporto ANT+ è stato provato con una chiavetta CooSpo (ANT "
        "USBStick2) e con due fasce, la Magene H303 e la Polar H10. La chiavetta va preparata una volta sola "
        "(vedi sotto).",
    ]),
    ("tab", [
        "Fascia o sensore",
        "Collegamento",
        "Stato",
        "Note",
    ], [
        [
            "Magene H303",
            "Bluetooth e ANT+",
            "Provata in Bluetooth e in ANT+",
            "Manda il battito al minuto circa due volte al secondo e ne ricava gli intervalli fra i battiti, in "
            "tutti e due i collegamenti: l'onda del battito risulta molto più piccola del vero (vedi sotto).",
        ],
        [
            "Polar H10",
            "Bluetooth e ANT+",
            "Provata in Bluetooth e in ANT+",
            "Manda gli intervalli veri fra un battito e l'altro, in tutti e due i collegamenti. È la fascia "
            "consigliata.",
        ],
        [
            "Polar H9, H7",
            "Bluetooth (H9 anche ANT+)",
            "Dovrebbero funzionare, non provate",
            "",
        ],
        [
            "Garmin HRM-Dual, HRM-Pro",
            "Bluetooth e ANT+",
            "Dovrebbero funzionare, non provate",
            "",
        ],
        [
            "Wahoo TICKR, Coospo H6 e H808S",
            "Bluetooth e ANT+",
            "Dovrebbero funzionare, non provate",
            "",
        ],
        [
            "Bracciali ottici (Polar Verity Sense, Coospo HW807)",
            "Bluetooth",
            "Dovrebbero funzionare, non provati",
            "Misurano il battito con la luce: un po' meno precisi nell'onda del battito.",
        ],
    ], [4.3, 3.6, 3.4, 5.3]),
    ("p", "«Dovrebbero funzionare» è una deduzione: queste fasce dichiarano lo stesso servizio standard che il "
          "gioco legge, ma non sono state provate con Ryōkan. Gli orologi non sono nell'elenco: anche quando "
          "trasmettono il battito, lo misurano con la luce al polso e lo aggiornano lentamente, e l'onda del "
          "battito, che cambia a ogni respiro, si perde. Per questo gioco una fascia toracica dà risultati "
          "migliori."),
    ("p", "**Magene H303 e Polar H10 a confronto.** Con la stessa persona e lo stesso respiro guidato a 6 respiri "
          "al minuto, l'onda del battito misurata dal gioco era di 17-28 battiti con la Polar H10 e di 3-7 con la "
          "Magene. La Magene manda un battito al minuto che è una media di più battiti, e la media appiattisce "
          "l'onda. La variabilità battito per battito (RMSSD) era di 40-53 millisecondi con la H10 e di 14 con la "
          "Magene, un valore falso perché calcolato su intervalli ricavati dal battito al minuto: con la Magene "
          "la metà degli intervalli era uguale al precedente, con la H10 l'1%. Con la Magene il gioco funziona, "
          "ma premia un'onda più piccola e meno precisa. Con la H10 il Bluetooth e l'ANT+ si equivalgono: in sei "
          "sessioni gli intervalli ricevuti coprivano tutto il tempo, senza battiti persi."),
    ("p", "**Preparare la chiavetta ANT+** (una volta sola). Su Windows la chiavetta deve usare il driver WinUSB: "
          "scarica il programma Zadig da [zadig.akeo.ie](https://zadig.akeo.ie/), inserisci la chiavetta, in "
          "Zadig scegli *Options* → *List All Devices*, seleziona «ANT USBStick2» (o «ANT USB-m Stick»), scegli "
          "il driver WinUSB e premi *Install Driver* (o *Replace Driver*, se la chiavetta aveva già un driver). "
          "Dopo questo passaggio Garmin Express non vede più la chiavetta; si torna indietro disinstallando il "
          "dispositivo da Gestione dispositivi. Su Linux serve il permesso di usare la chiavetta: si aggiunge una "
          "regola udev con il comando qui sotto e si reinserisce la chiavetta. Su macOS non serve preparazione."),
    ("nota", "echo 'SUBSYSTEM==\"usb\", ATTRS{idVendor}==\"0fcf\", ATTRS{idProduct}==\"1008\", MODE=\"0666\"' | sudo "
             "tee /etc/udev/rules.d/ant-usb.rules  (per la chiavetta USB-m il codice prodotto è 1009)"),
    ("p", "**Se la chiavetta riceve pochi battiti.** ANT+ trasmette con poca potenza e sempre sulla stessa "
          "frequenza, 2457 MHz, che sta dentro i canali 10, 11 e 12 del Wi-Fi a 2,4 GHz. Se il router usa uno di "
          "questi canali, la chiavetta perde la maggior parte dei messaggi: in una prova, con il Wi-Fi sul canale "
          "11 ne arrivava il 15%, sul canale 5 il 98%. Il canale si vede su Windows nelle proprietà della rete "
          "Wi-Fi e si cambia nelle impostazioni del router, scegliendo un canale fra 1 e 5. In alternativa si usa "
          "la rete a 5 GHz, se il router ce l'ha, oppure si spegne il Wi-Fi mentre si gioca: il gioco non ha "
          "bisogno di Internet. Aiuta anche tenere la chiavetta vicina alla fascia, per esempio con una prolunga "
          "USB. Quando arriva meno di un battito al secondo, il Respiro lo dice con un avviso."),
    ("h1", "3. Installazione: versioni portatili"),
    ("p", "È la strada più semplice: dentro il pacchetto c'è già tutto, compreso Python. Non si installa niente e "
          "non si tocca il resto del computer. I dati delle partite vanno in **Documenti\\Ryokan\\dati** (la "
          "cartella viene creata alla prima partita); si può scegliere un'altra cartella nelle Impostazioni."),
    ("h2", "Windows"),
    ("ol", [
        "Copia **Ryokan-1.3.0-windows.zip** dove preferisci, per esempio in Documenti.",
        "Clic destro sul file → **Estrai tutto…** → Estrai. Nasce la cartella Ryokan-1.3.0-windows (alcune "
        "migliaia di file: ci vuole qualche minuto). Non avviare il gioco aprendo lo zip con un doppio clic e "
        "cliccando dentro: Windows lo farebbe partire da una cartella temporanea senza le altre parti.",
        "Apri la cartella e fai doppio clic su **Ryokan.bat**. La prima volta Windows può mostrare l'avviso "
        "«Windows ha protetto il PC»: clic su *Ulteriori informazioni* → *Esegui comunque*.",
        "Se la finestra non compare, avvia **Ryokan (con messaggi).bat**: una finestra nera mostra l'errore. "
        "Gli errori vengono scritti anche in %APPDATA%\\Ryokan\\errori.log.",
    ]),
    ("h2", "Linux (x86_64)"),
    ("ol", [
        "Copia **Ryokan-1.3.0-linux-x86_64.run** nella cartella personale.",
        "In un terminale: *sh Ryokan-1.3.0-linux-x86_64.run*. Il pacchetto si estrae in ~/Ryokan-1.3.0 e avvia "
        "il gioco. Con *--cartella DOVE* si sceglie un'altra cartella, con *--solo-estrai* lo si estrae senza "
        "avviarlo.",
        "Le volte successive si avvia con **~/Ryokan-1.3.0/Ryokan.sh**.",
        "Per leggere la scheda serve il permesso sulla porta seriale: di solito basta aggiungersi al gruppo "
        "dialout (*sudo usermod -aG dialout $USER*, poi uscire e rientrare). La porta della scheda si chiama di "
        "solito /dev/ttyUSB0.",
    ]),
    ("h2", "macOS"),
    ("ol", [
        "Scegli lo zip del tuo processore: **Ryokan-1.3.0-macos-arm64.zip** per i Mac con chip Apple (M1 e "
        "successivi), **Ryokan-1.3.0-macos-x86_64.zip** per i Mac con processore Intel. Scompattalo con un "
        "doppio clic.",
        "Ryōkan non è firmato da uno sviluppatore registrato presso Apple, quindi macOS lo blocca la prima "
        "volta. Fai clic destro su **Ryokan.app** → *Apri*, poi di nuovo *Apri*. Su macOS 15 e successivi: "
        "prova ad aprirlo, chiudi l'avviso, poi in *Impostazioni di Sistema* → *Privacy e sicurezza* premi "
        "*Apri comunque*.",
        "Se macOS dice che l'applicazione è danneggiata, apri il Terminale e scrivi *xattr -dr "
        "com.apple.quarantine* seguito dal percorso della cartella (si può trascinare la cartella nella "
        "finestra del Terminale). Il comando toglie il segno «scaricato da Internet».",
        "Alla prima connessione della fascia macOS chiede il permesso di usare il Bluetooth: va concesso. Se "
        "l'applicazione non parte, **Ryokan.command** apre il Terminale e mostra i messaggi. Le istruzioni sono "
        "anche nel file LEGGIMI-macOS.txt.",
    ]),
    ("h2", "Che cosa c'è nella cartella"),
    ("tab", [
        "Nella cartella",
        "Che cos'è",
    ], [
        [
            "Ryokan.bat, Ryokan.sh, Ryokan.app",
            "Avvia il gioco (Windows, Linux, macOS)",
        ],
        [
            "Ryokan (con messaggi).bat, Ryokan.command",
            "Avvia il gioco mostrando gli eventuali errori",
        ],
        [
            "python",
            "Python 3.13 autonomo con le librerie (BrainFlow, pygame-ce, NumPy, Matplotlib, Bleak, pySerial, "
            "openant, pyusb)",
        ],
        [
            "ryokan",
            "Il gioco: codice, testi nelle quattro lingue, immagini, suoni, caratteri",
        ],
        [
            "Guida_Ryokan_IT.pdf e traduzioni",
            "Questa guida in italiano, inglese, francese e spagnolo",
        ],
        [
            "LEGGIMI.md, README.md, LISEZMOI.md, LEAME.md",
            "Istruzioni brevi nelle quattro lingue",
        ],
        [
            "LICENSE.txt, LICENSE-CC-BY-NC-SA-4.0.txt, CREDITI_IT.md",
            "Licenze e crediti di immagini, suoni, caratteri, librerie",
        ],
    ], [6.4, 10.2]),
    ("p", "Per aggiornare a una nuova versione basta scompattarla e avviarla. Le impostazioni stanno in "
          "%APPDATA%\\Ryokan su Windows e in ~/.config/ryokan su Linux e macOS, i dati delle partite in "
          "Documenti\\Ryokan\\dati: la versione nuova li ritrova, e la prima volta prende anche le impostazioni di una "
          "versione precedente che le teneva accanto al programma. Le opzioni nuove partono dal valore consigliato, "
          "e restano le scelte che avevi cambiato."),
    ("h1", "4. Installazione: versione da riga di comando"),
    ("p", "Per chi usa già Python. Serve Python 3.10 o più recente."),
    ("ol", [
        "Copia la cartella Ryokan (quella con pyproject.toml) dove vuoi.",
        "Apri un terminale (su Windows il Prompt dei comandi o PowerShell) ed entra nella cartella, per esempio "
        "*cd Documenti/Ryokan*.",
        "Installa con *python -m pip install .*: installa solo le librerie che mancano.",
        "Avvia con *ryokan* oppure *python -m ryokan*.",
    ]),
    ("p", "Si può anche giocare senza installare: dalla cartella Ryokan basta *python -m ryokan*, se le librerie "
          "ci sono già. Con *python -m ryokan --versione* si vede la versione. Le impostazioni, come nelle versioni "
          "portatili, stanno in %APPDATA%\\Ryokan su Windows e in ~/.config/ryokan su Linux e macOS; la variabile d'ambiente "
          "RYOKAN_CONFIG permette di indicare un'altra cartella."),
    ("h1", "5. Primo avvio"),
    ("h2", "Lingua"),
    ("p", "In alto a destra nella schermata iniziale: IT, EN, FR, ES (italiano, inglese, francese, spagnolo). Al "
          "primo avvio il gioco è in inglese; la lingua scelta resta salvata."),
    ("h2", "Finestra, schermo intero e risoluzione"),
    ("p", "Il gioco si apre in una finestra che riempie quasi tutto lo schermo; la finestra si può allargare o "
          "stringere con il mouse. F11, oppure la voce «Schermo intero» nelle Impostazioni, passa allo schermo "
          "intero e torna indietro, in qualunque momento: una misura in corso continua."),
    ("p", "Il disegno di riferimento è quello di un portatile 1366×768. Su schermi diversi tutto viene ingrandito "
          "o rimpicciolito in proporzione, senza tagliare niente, da 800×600 al 4K. Sui piccoli schermi il testo "
          "risulta più piccolo; sui grandi, ingrandito, è un poco meno nitido che alla misura vera."),
    ("h2", "Impostazioni"),
    ("img", "02_impostazioni.png", "Le impostazioni, con la modalità sviluppatore accesa."),
    ("tab", [
        "Voce",
        "Che cosa fa",
        "Valore iniziale",
    ], [
        [
            "Lingua",
            "Italiano, inglese, francese, spagnolo.",
            "inglese",
        ],
        [
            "Porta della scheda",
            "La porta seriale della Knight Board. Accanto compaiono le porte trovate: un clic le sceglie.",
            "COM5 (Windows), /dev/ttyUSB0",
        ],
        [
            "Cartella dei dati",
            "Dove vanno partite, tarature e progressi.",
            "Documenti\\Ryokan\\dati",
        ],
        [
            "Riprese per partita, minuti per ripresa",
            "Lunghezza della partita. Si cambiano anche nella schermata che precede la partita.",
            "3 da 2 minuti",
        ],
        [
            "Riposo iniziale",
            "Secondi di riposo a occhi aperti all'inizio: servono a scegliere la soglia.",
            "60 s",
        ],
        [
            "Respiro (durata)",
            "Minuti di respiro guidato. Si cambiano anche nella schermata del Respiro.",
            "10",
        ],
        [
            "Compito mentale",
            "Il compito suggerito nella Lanterna: parole che cominciano con una lettera, cose di una categoria "
            "(animali, città, mestieri…) oppure contare all'indietro di 3 in 3. A ogni ripresa, e ogni minuto "
            "dentro la ripresa, il gioco propone una lettera, una categoria o un numero di partenza nuovi.",
            "parole",
        ],
        [
            "Livello",
            "Facile, Normale o Difficile: quanto meglio del tuo riposo devi fare per avere il premio (capitolo 6, "
            "«Come il gioco decide il premio»).",
            "Normale",
        ],
        [
            "Rete 50 Hz / 60 Hz",
            "La frequenza della corrente elettrica del tuo paese: 50 Hz in Europa, Africa e gran parte dell'Asia, "
            "60 Hz in Nord America, in parte del Sud America e del Giappone. Il controllo del contatto e il gioco "
            "misurano il ronzio a questa frequenza; se il controllo del contatto vede il ronzio dell'altra, lo "
            "dice.",
            "50 Hz",
        ],
        [
            "Musica nei menu",
            "Musica lenta (cetra guzheng e flauto xiao, composta e sintetizzata dal programma) nelle schermate "
            "prima del gioco. Si spegne da sola durante controllo del contatto, taratura e giochi.",
            "sì",
        ],
        [
            "Volume, suoni d'ambiente, suono del respiro",
            "L'ambiente è basso (campanelli o stagno secondo la stagione; d'inverno nessuno, perché nei giochi il "
            "vento è un segnale) per non disturbare la misura.",
            "7, sì, sì",
        ],
        [
            "Modalità sviluppatore",
            "Mostra il rigioco di registrazioni, la prova dei compiti e la prova di onestà (capitolo 11).",
            "no",
        ],
        [
            "Schermo intero",
            "Gioco a tutto schermo.",
            "no",
        ],
    ], [4.0, 9.6, 3.0]),
    ("h2", "Chi gioca"),
    ("p", "Ogni persona ha i propri dati, le proprie tarature e i propri progressi (palle ricamate, campanelle, "
          "minuti di respiro, respiro migliore). Scegli un nome dalla lista o scrivine uno nuovo e premi Crea."),
    ("h1", "6. Il percorso di una partita"),
    ("p", "Dopo Gioca si sceglie il gioco e da dove viene il segnale: con il casco NeuroPawn, oppure «Prova senza "
          "casco» (segnale simulato, capitolo 11). Per il Respiro si sceglie fra «Con il casco», che registra "
          "anche l'EEG, al solo scopo però di guardarlo dopo, e «Senza casco (solo fascia)». Dal casco alla "
          "taratura, le quattro tappe della preparazione (Casco, Collegamento, Contatto, Taratura) sono segnate "
          "in alto a destra, con quella in corso evidenziata."),
    ("img", "03_modalita.png", "La scelta del gioco e della sorgente del segnale."),
    ("h2", "1 · Il casco"),
    ("p", "Lo schema della testa mostra le posizioni. Per ognuna si indica il tipo di elettrodo (secco, gel, "
          "coppetta d'oro, e per Cz, AF7 e AF8 anche «non montato»: un clic cambia) e da che parte è la pinza "
          "all'orecchio. Le scelte restano salvate. Se cambi tipo di elettrodo rispetto all'ultima volta, il "
          "gioco consiglia la taratura completa."),
    ("h2", "2 · Collegamento"),
    ("p", "Il gioco apre la porta, fa fino a tre tentativi e accende i canali uno alla volta. Ci vogliono circa "
          "20 secondi."),
    ("h2", "3 · Controllo del contatto"),
    ("p", "Prima di cominciare conviene controllare che ogni filo sia nel suo ingresso giusto della scheda e "
          "spinto fino in fondo: un filo nell'ingresso sbagliato o inserito a metà dà ronzio su molti elettrodi "
          "insieme."),
    ("p", "Dieci secondi immobili a occhi aperti. Poi suona il primo bip, insieme alla scritta «Stringi i denti "
          "adesso» e a un conto alla rovescia: si stringono subito i denti e si tengono stretti fino al secondo "
          "bip, tre secondi dopo. Alla fine una mappa della testa segna ogni elettrodo: un cerchio verde con ✓ se "
          "è a posto, un anello rosso con ✗ se va sistemato. Accanto, per ogni elettrodo da sistemare, il gioco "
          "dice che cosa non va e che cosa fare. Il pulsante «Dettagli» mostra i numeri."),
    ("img", "05_contatto.png", "Il controllo del contatto: in verde gli elettrodi a posto, in rosso quelli da sistemare, con che cosa "
            "fare."),
    ("p", "Nei dieci secondi di quiete lo schermo mostra solo un punto e un anello che si chiude piano, perché "
          "non ci sia niente da leggere. Nel risultato contano gli elettrodi che servono al gioco scelto: per il "
          "Temari O1, O2 e Pz, per la Lanterna anche Fz e FCz. Un altro elettrodo da sistemare è segnato da un "
          "anello dorato, con la nota che non serve a questo gioco, e non impedisce di giocare."),
    ("tab", [
        "Controllo",
        "Buono se",
        "Se non va",
    ], [
        [
            "Segnale (ampiezza a riposo)",
            "sotto 60 µV (150 µV per AF7 e AF8, che vedono gli ammiccamenti)",
            "«troppo agitato»: contatto che si muove o scarso",
        ],
        [
            "Ronzio di rete (50 o 60 Hz)",
            "sotto 35 µV",
            "«ronzio elettrico»: contatto debole, cavo vicino a una presa. Se è alto quasi su tutti gli elettrodi "
            "insieme la causa è comune: computer attaccato alla presa, pinza che tocca poco il lobo, fili poco "
            "inseriti",
        ],
        [
            "Reazione ai denti stretti",
            "il segnale dei muscoli cresce almeno 3 volte (1,5 volte per O1 e O2, lontani dalla mascella)",
            "«non sente i denti»: l'elettrodo non tocca la pelle",
        ],
        [
            "Saturazione",
            "mai al limite della scheda",
            "«saturo»: l'elettrodo non tocca",
        ],
        [
            "Canali tutti uguali",
            "i canali sono diversi fra loro",
            "pinza dell'orecchio o riferimento staccati",
        ],
    ], [4.2, 5.6, 6.8]),
    ("p", "Si può ripetere il controllo o continuare lo stesso: i tratti disturbati non vengono premiati. Ogni "
          "controllo salva il segnale grezzo e i risultati nella cartella dei dati, in «ryokan-contatto», così un "
          "controllo dubbio si può riguardare dopo."),
    ("h2", "4 · Taratura del giorno"),
    ("p", "Pochi gesti guidati dai bip. Il gioco misura quanto ogni gesto alza il segnale rispetto al riposo e "
          "usa metà della risposta come soglia del disturbo, entro limiti sicuri."),
    ("tab", [
        "Versione",
        "Gesti",
        "Quando conviene",
    ], [
        [
            "Breve (circa 1 minuto)",
            "riposo, ammiccamenti, deglutizione (e denti stretti se il controllo del contatto non li ha misurati)",
            "di solito: le altre soglie vengono dall'ultima completa",
        ],
        [
            "Completa (circa 3 minuti)",
            "riposo, ammiccamenti, denti, fronte, deglutizione, testa girata, testa in avanti, riposo finale",
            "la prima volta, se l'ultima completa ha più di 14 giorni, se sono cambiati gli elettrodi",
        ],
        [
            "Riusa quella di oggi",
            "nessuno",
            "se oggi hai già fatto una taratura con gli stessi elettrodi e non hai tolto il casco",
        ],
    ], [4.0, 7.0, 5.6]),
    ("p", "La taratura si controlla da sola, senza bisogno di leggere numeri. Ogni passo viene giudicato appena "
          "finisce:"),
    ("ul", [
        "**la quiete** è buona se al massimo un quarto dei secondi ha disturbi di muscoli, di testa che si "
        "muove o di onde lente sugli elettrodi lontani dagli occhi (gli ammiccamenti spontanei non contano: a "
        "occhi aperti sono normali);",
        "**un gesto** «si vede bene» se alza il segnale abbastanza da poterne tarare la soglia e almeno metà "
        "delle ripetizioni si riconoscono; «si vede poco» se se ne riconosce solo qualcuna; «quasi non si vede» "
        "se nessuna.",
    ]),
    ("p", "Se un passo non va, lo schermo dice perché e come rifarlo meglio (per esempio «ammicca subito al bip, "
          "chiudendo bene gli occhi»), e si sceglie fra ripeterlo (tasto R) o andare avanti (SPAZIO). Ogni passo "
          "si può tentare al massimo tre volte. I tentativi scartati restano nel file grezzo, segnati dal "
          "marcatore 98, ma non entrano nel calcolo. Se un gesto non si vede, per quel disturbo il gioco usa i "
          "valori di partenza, che vanno bene quasi sempre; se la quiete resta agitata, nessuna soglia viene "
          "tarata, perché con un riferimento agitato le soglie verrebbero troppo sensibili."),
    ("img", "06_taratura_esito.png", "Un passo da rifare: che cosa non va, come rifarlo, e la scelta fra ripetere e andare avanti."),
    ("p", "Alla fine un riassunto con ✓ (bene), ! (da notare) e ✗ (non riuscito) dice se si può giocare, cosa "
          "farà il gioco con ogni disturbo e quali elettrodi controllare. I gesti riconosciuti bene stanno in una "
          "riga sola. Un gesto può anche vedersi bene ma essere molto più debole, o più forte, che nelle tarature "
          "precedenti: la sua riga lo dice con un «!». La taratura vale lo stesso; un gesto più debole del solito "
          "spesso vuol dire che un elettrodo tocca meno bene del solito, e conviene controllarlo. Se conviene "
          "rifarla compare il pulsante «Rifai la taratura»."),
    ("img", "07_taratura_riassunto.png", "Il riassunto della taratura: qui la deglutizione non si è vista e il gioco usa per quel disturbo i "
            "valori di partenza."),
    ("h2", "5 · La partita"),
    ("ul", [
        "**Riposo** (60 secondi): occhi aperti, sguardo morbido sul paesaggio. I primi 30 secondi servono a "
        "conoscere il tuo segnale calmo, il resto a scegliere la soglia. Se ci sono troppi disturbi il riposo "
        "si allunga di 30 secondi.",
        "**Solo nella Lanterna, 30 secondi di prova del compito.** Prima un riquadro mostra il compito; quando "
        "premi SPAZIO il riquadro sparisce e resta solo la scena, perché leggere durante la misura farebbe "
        "muovere gli occhi. Alla fine il gioco dice se il tuo indice di concentrazione è salito in modo chiaro "
        "(almeno 0,3 deviazioni standard sopra il riposo), poco, o se i disturbi non hanno permesso di capirlo, e "
        "usa la risposta per aggiornare i pesi dell'indice (capitolo 8).",
        "**Ripresa**: il gioco risponde alla mente. In alto resta solo «Ripresa 1 di 3», così lo sguardo non ha "
        "niente da leggere. Nella Lanterna la voce del compito (la lettera, la categoria o il numero di "
        "partenza) è scritta, tenue, sulla carta della lanterna; ogni minuto cambia, con un suono leggero, e "
        "per qualche secondo si vede più marcata. Numero e durata delle riprese si scelgono nella schermata che "
        "precede la partita, con i pulsanti in basso; consigliate 3 riprese da 2 minuti.",
        "**Pausa** fra le riprese: prima il gioco ti fa rivedere quello che la ripresa ha guadagnato, i punti "
        "ricamati uno alla volta sulla palla grande (Temari) o le campanelle che si riaccendono una dopo "
        "l'altra (Lanterna), ciascuno con la sua nota; SPAZIO salta. Poi si respira, ci si sgranchisce, e "
        "SPAZIO continua. La pausa dice quanto è salita l'Alfa (Temari) o l'indice di concentrazione (Lanterna) "
        "rispetto al riposo, quanto tempo è andato perso per i disturbi e per quale disturbo soprattutto.",
        "**Fine**: una poesia di Ryōkan e una stampa di Hiroshige della stagione, i risultati, un riquadro «Che "
        "cosa vuol dire» e il rapporto.",
    ]),
    ("img", "12_temari_pausa.png", "La pausa fra le riprese del Temari: i punti ricamati nella ripresa ricompaiono uno alla volta sulla "
            "palla grande, ciascuno con la sua nota."),
    ("p", "Esc ferma la partita e chiede che cosa fare: S salva quello che c'è, X la scarta, un altro tasto "
          "continua. Mentre la domanda è aperta il tempo della ripresa non corre. Dopo X, per 6 secondi un avviso "
          "permette di cambiare idea: Z salva comunque la partita. **Segnale interrotto.** Se la scheda non manda "
          "dati per 4 secondi (cavo staccato, batteria scarica, collegamento perso), la partita si ferma da sola "
          "e dice che cosa controllare; R ricollega la scheda, e quando i dati tornano la ripresa riparte da dove "
          "era. Il tempo senza segnale non conta, e il file della partita registra le interruzioni."),
    ("h2", "Come il gioco decide il premio"),
    ("p", "La soglia, cioè il livello che la misura deve superare per avere il premio, parte dal tuo riposo. Il "
          "gioco tiene tutti i valori del riposo e li mette in ordine: al livello Normale, nella prima ripresa la "
          "soglia è più alta del 55% dei momenti del riposo, nella seconda del 62%, nella terza e nelle "
          "successive del 70%. Così il premio arriva solo quando fai meglio del tuo riposo, e un po' meglio a "
          "ogni ripresa."),
    ("tab", [
        "Livello",
        "Ripresa 1",
        "Ripresa 2",
        "Ripresa 3 e seguenti",
    ], [
        [
            "Facile",
            "50%",
            "55%",
            "60%",
        ],
        [
            "Normale",
            "55%",
            "62%",
            "70%",
        ],
        [
            "Difficile",
            "62%",
            "70%",
            "80%",
        ],
    ], [2.6, 2.2, 2.2, 3.2]),
    ("p", "Durante una ripresa la soglia può solo salire: ogni 10 secondi il gioco guarda gli ultimi 30 e, se il "
          "premio è arrivato molto più spesso dell'obiettivo (circa metà del tempo nel Temari, due terzi nella "
          "Lanterna), la alza un poco. Non scende mai sotto il livello di partenza della ripresa, e se alla fine di "
          "una ripresa è più alta del livello della successiva, la ripresa successiva parte da lì. I momenti in cui "
          "un segnale di sonnolenza ferma il premio non contano in questo calcolo. Se il premio arriva quasi sempre o "
          "quasi mai, alla fine il gioco suggerisce di cambiare livello."),
    ("p", "Le soglie sono scelte di progetto, non valori presi da uno studio: servono a far sì che il premio "
          "segnali un cambiamento rispetto al riposo di quel giorno, e non uno stato che c'era già."),
    ("p", "Il premio non segue il singolo istante: il gioco guarda la media degli ultimi 3 secondi di segnale "
          "pulito, perché da un istante all'altro l'EEG cambia quasi a caso. Per questo la palla e la lanterna "
          "rispondono con qualche secondo di ritardo: quando provi qualcosa, aspetta 3-5 secondi prima di "
          "giudicarne l'effetto. La palla si colora e torna grigia, e la luce cresce e cala, alla stessa "
          "velocità: restano accese solo finché il segnale resta sopra la soglia."),
    ("p", "Prima e dopo la partita il gioco chiede un numero da 0 a 10: nel Temari quanta calma senti, nella "
          "Lanterna quanto ti sembra facile concentrarti. Si può saltare. Alla fine i due numeri compaiono nei "
          "risultati e restano nei dati, così con il tempo puoi vedere se le partite con più premio sono anche "
          "quelle in cui ti senti meglio."),
    ("h1", "7. I tre giochi"),
    ("h2", "Temari (quiete)"),
    ("p", "Il temari è una palla ricamata a mano, un gioco tradizionale giapponese: si avvolge un filo intorno a "
          "un'anima morbida e sopra si ricamano disegni colorati. Davanti alla capanna, la palla di Ryōkan resta "
          "ferma sul prato, con il centro all'altezza dell'orizzonte, dove lo sguardo si posa diritto, e si "
          "colora quando l'Alfa della nuca (media di O1, O2, Pz) supera la soglia; quando il premio manca torna "
          "grigia. Non si muove mai e il colore cambia lentamente e in modo uniforme, perché seguire un oggetto "
          "con gli occhi ed effetti visivi vivaci abbassano proprio l'Alfa della nuca e disturbano gli elettrodi. "
          "Il paesaggio fa da specchio alla mente, con movimenti lenti e piccoli: quando l'Alfa è lontana dalla "
          "soglia cade più neve (petali o foglie, secondo la stagione) e l'albero ondeggia un poco; quando la "
          "mente si quieta la neve si dirada e l'albero si ferma. Il segnale principale è il suono: il vento "
          "soffia forte con la mente agitata e tace con la mente quieta, e mentre la palla è a colori risuona una "
          "campana tibetana, così il gioco si segue anche senza guardare. Il vento segue il più alto fra il "
          "colore della palla e la vicinanza della misura alla soglia, con qualche secondo di ritardo; nel riposo "
          "iniziale e nelle pause resta a metà, sempre uguale, per non cambiare la misura di riferimento."),
    ("p", "Se la Theta della nuca cresce rispetto all'Alfa più di quanto faceva nel riposo, il premio si ferma: "
          "un rapporto Theta/Alfa che sale è un segno di sonnolenza o di mente che vaga (Braboszcz e Delorme, "
          "2011). Il rapporto, e non la Theta da sola, distingue la quiete dalla sonnolenza, perché nella "
          "meditazione crescono spesso insieme Alfa e Theta (Lomas et al., 2015). Gioca con gli occhi aperti: "
          "chiuderli alza molto l'Alfa e darebbe il premio senza nessun cambiamento della mente (capitolo 8)."),
    ("p", "Ogni 20 secondi a colori, sommati fra le partite, aggiungono un punto al crisantemo ricamato. Con 48 "
          "punti la palla è finita, entra nella collezione e se ne comincia una con altri colori. Durante la "
          "ripresa la sera scende piano sul paesaggio."),
    ("img", "11_temari_ripresa.png", "Temari: la palla a colori davanti alla capanna; in alto solo il numero della ripresa."),
    ("p", "Le bande sono personali: nei primi 30 secondi di riposo il gioco cerca il tuo picco Alfa (la frequenza "
          "a cui la tua Alfa è più forte, di solito fra 8 e 12 oscillazioni al secondo) e sposta l'Alfa e la "
          "Theta attorno a quel picco. Se il picco non si vede chiaramente restano le bande 8-12 e 4-7 Hz. Il "
          "rapporto dice quale picco è stato trovato."),
    ("p", "Alla fine il riquadro «Che cosa vuol dire» spiega di quanto è salita la tua Alfa rispetto al riposo in "
          "ogni ripresa (in percentuale), se è cresciuta da una ripresa all'altra, quanto tempo è andato perso "
          "per i disturbi e come è andata rispetto alla partita precedente."),
    ("img", "13_temari_fine.png", "La fine del Temari: le palle della collezione, la poesia e il riquadro «Che cosa vuol dire»."),
    ("p", "**Come aiutare la palla:** non spingerla. Sguardo morbido, mascella e spalle sciolte, respiro lento; "
          "se arriva un pensiero, lasciarlo passare."),
    ("h2", "Lanterna (concentrazione)"),
    ("p", "È sera. Al centro dello schermo c'è una lanterna di carta che non si muove mai, così gli occhi possono "
          "restare fermi o socchiusi. Finché la concentrazione regge la fiamma si alza e l'alone si allarga; "
          "quando cala, la luce si raccoglie, in pochi secondi. Ogni secondo di buona luce scalda il colore della "
          "carta e allarga la pozza di luce sul terreno, che non torna indietro. Ogni 15 secondi di buona luce "
          "suona una campanella, ogni volta una nota più alta della scala pentatonica, e si accende uno dei "
          "cinque campanelli appesi sotto la lanterna. Le campanelle permettono di seguire il gioco anche a occhi "
          "socchiusi."),
    ("p", "Concentrarsi, qui, vuol dire tenere vivo un compito mentale silenzioso. Il gioco ne suggerisce uno "
          "(parole con una lettera, cose di una categoria, numeri all'indietro), ma va bene anche un compito "
          "proprio. Il gioco lo misura con un indice di concentrazione fatto di due segnali, l'Alfa della nuca e "
          "la Theta della fronte, confrontati con il tuo riposo senza compito, più un freno per la sonnolenza. "
          "All'inizio le due parti pesano uguale. A ogni prova del compito, e con la prova dei compiti, il gioco "
          "guarda quale delle due risponde di più in te, l'Alfa che scende o la Theta che sale, e le dà un po' "
          "più di peso, perché le misure che seguono meglio l'attenzione cambiano da persona a persona (Fahimi et "
          "al., 2017). Le prove si sommano di partita in partita, quindi i pesi si spostano piano, e nessuna "
          "delle due parti scende sotto un quinto. Una prova con segni di sonnolenza non conta. I pesi usati sono "
          "scritti nel riquadro finale."),
    ("p", "**L'Alfa della nuca** (O1, O2, Pz) scende di solito quando la mente lavora su parole e significati, e sale "
          "con la calma e il rilassamento; con alcuni compiti rivolti all'interno, come il calcolo a mente, può invece "
          "salire, e per questo il gioco consiglia parole o categorie. **La Theta della fronte** (Fz, FCz) cresce con "
          "lo sforzo mentale e con la memoria di lavoro, ma non in tutte le persone in modo chiaro. **La Theta della "
          "nuca** sale con la sonnolenza e con i pensieri che vagano: il gioco conta solo la Theta che sale davanti "
          "più che dietro, e se quella della nuca supera di una deviazione standard il tuo riposo la lanterna si "
          "abbassa quasi a una brace. L'indice di impegno e gli ammiccamenti finiscono nei dati ma non decidono il "
          "premio. Le ragioni di queste scelte, con gli studi su cui si basano, sono nel capitolo 8."),
    ("p", "Fz è l'elettrodo con il contatto più fragile, e un contatto che peggiora alza le onde lente e potrebbe "
          "accendere la lanterna per motivi tecnici. Per questo il gioco controlla il ronzio di rete su Fz e FCz: "
          "se sale di oltre 4 volte rispetto al riposo, il premio si sospende."),
    ("p", "Gli ammiccamenti e i movimenti degli occhi disturbano proprio Fz e FCz: in quei momenti la lanterna "
          "non riceve premio. Per riconoscerli il gioco guarda anche AF7 e AF8, sopra gli occhi, dove un "
          "ammiccamento è molto più grande. Chi ammicca spesso vedrà la lanterna in pausa per una parte del "
          "tempo; la soglia si adatta solo sui tratti puliti, quindi le pause non rendono il gioco più facile o "
          "più difficile."),
    ("img", "11_lanterna_ripresa.png", "Lanterna: la fiamma alta, la voce del compito scritta sulla carta, la pozza di luce e i campanelli "
            "sotto la lanterna."),
    ("p", "Alla fine il riquadro «Che cosa vuol dire» spiega di quanto è salito l'indice della Lanterna rispetto "
          "al riposo, che cosa ha fatto l'Alfa della nuca, per quanto tempo c'era sonnolenza e come è andata la "
          "prova del compito."),
    ("img", "13_lanterna_fine.png", "La fine della Lanterna, con il riquadro «Che cosa vuol dire»."),
    ("p", "**Come tenere accesa la lanterna:** resta sul compito anche quando le parole non vengono: cercare con "
          "calma conta quanto trovare. Lo sforzo dei muscoli non aiuta: se stringi denti o fronte si alza una "
          "folata di vento, la fiamma vacilla e il premio si ferma. Concentrarsi non è stringere."),
    ("h2", "Respiro"),
    ("p", "Il Respiro è un biofeedback del battito e aiuta a calmarsi con il respiro, per esempio quando l'ansia "
          "accelera il cuore. Si respira seguendo la luna: si apre inspirando, si chiude espirando. Si può fare "
          "anche a occhi chiusi: il suono segue la luna, qualunque sia la durata delle fasi: un accordo chiaro "
          "che cresce mentre la luna si apre, uno più grave che cala mentre si chiude, quindi si sente quando "
          "cambiare fase e quanto dura ciascuna. I due suoni si spengono con la voce «Suono del respiro» delle "
          "Impostazioni. La durata si sceglie nella schermata del Respiro: consigliati 10 minuti."),
    ("p", "**L'onda del battito.** Il cuore non batte come un metronomo. Quando inspiri accelera un po', quando "
          "espiri rallenta: per esempio passa da 60 a 70 battiti al minuto e torna a 60, a ogni respiro. La "
          "differenza, qui 10, è l'onda del battito (in medicina si chiama aritmia sinusale respiratoria, ed è "
          "normale e sana). La fa soprattutto il nervo vago, una specie di freno del cuore che si allenta inspirando e "
          "si stringe espirando; la sua ampiezza dipende però anche da quanto lento e profondo è il respiro (capitolo "
          "8). Respirando lentamente, intorno ai 6 respiri al minuto, il respiro, il battito e i riflessi della "
          "pressione del sangue si muovono insieme e l'onda diventa la più ampia possibile: si chiama risonanza "
          "(Lehrer e Gevirtz, 2014). Il battito segue il respiro con un piccolo ritardo, che si nota di più a ritmi "
          "lenti: la curva rossa e la luna non coincidono del tutto, ed è normale."),
    ("p", "Con la fascia la partita comincia con un **ascolto** di due minuti a respiro libero: la luna sta ferma "
          "e si respira come viene. Poi la luna guida il respiro e a ogni respiro il gioco misura l'onda, cioè la "
          "differenza fra il battito più alto e il più basso di quel respiro. Il premio arriva per ogni respiro "
          "in cui l'onda è ampia almeno come la tua **onda abituale** e segue il respiro con regolarità: il "
          "battito sale e scende insieme alla luna, non a scatti. L'onda abituale è la mediana delle tue ultime "
          "cinque sessioni; nei giorni in cui l'onda è più piccola del solito, il premio va ai respiri migliori "
          "della sessione, quelli sopra la mediana degli ultimi dodici, e alla fine il gioco lo dice; la prima "
          "volta il gioco la misura sui primi sei respiri dopo che la luna ha finito di rallentare, e fino ad "
          "allora non dà premi. Con il premio la luna si circonda di un alone dorato. Dentro la luna una scritta "
          "dice a ogni respiro come va: l'onda del respiro appena finito, quanta ne serviva, e un consiglio se "
          "non bastava (espirare lento e fino in fondo, seguire la luna)."),
    ("p", "**Il pannello.** In basso, a sinistra, le barre dell'onda degli ultimi respiri, con il numero "
          "dell'ultima; in alto a destra l'onda che dà il premio e il battito; sotto, la curva rossa del battito "
          "sopra la curva tratteggiata del respiro guidato. Se dalla fascia arrivano troppo pochi battiti, un "
          "avviso in alto a sinistra dice che l'onda non si può misurare bene e che cosa fare. Con una fascia che "
          "manda gli intervalli veri fra un battito e l'altro, come la Polar H10, il gioco calcola il battito da "
          "ognuno di essi; altrimenti usa il battito al minuto della fascia, mediato su più battiti, che "
          "appiattisce l'onda."),
    ("p", "**Il paesaggio e il recupero.** Il paesaggio segue il tuo battito, come uno specchio. Quando il "
          "battito medio dell'ultimo respiro è sopra il tuo battito di riposo si alza il vento e lo stagno sotto "
          "la luna si increspa; quando scende, il vento cala e lo stagno torna liscio. Quando il battito scende a "
          "un nuovo minimo, o torna giù dopo una salita, si accende una lucciola, con una nota leggera. Se "
          "all'inizio il battito è alto, almeno 5 sopra il tuo riposo, e poi ci torna, suona la campana e compare "
          "una stella: è il recupero, e alla fine il gioco dice quanto ci hai messo. Il battito di riposo il gioco lo ricava da solo: è il valore di mezzo (la mediana) degli ascolti delle ultime dieci sessioni in cui hai segnato poca agitazione (da 0 a 3). Ne servono almeno tre; prima usa il minuto più basso delle ultime cinque sessioni, e prima ancora l'ascolto della sessione stessa. Il valore si aggiorna da solo: se i tuoi ascolti calmi cambiano, la linea li segue dopo qualche sessione, mentre un giorno isolato non la sposta. Le lucciole verdi invece si confrontano con l'ascolto di quel giorno, così anche in una giornata agitata si vede quando il battito torna giù. Prima e dopo la sessione il "
          "gioco chiede quanta agitazione senti, da 0 a 10: è il risultato che conta di più, perché in una "
          "sessione l'agitazione cambia più del battito. Con «Libero: trovi tu il modo» la luna resta ferma e "
          "nessuno guida il respiro: c'è solo il paesaggio, e sei tu a scoprire che cosa ti calma. Alla fine un "
          "grafico mostra il battito della sessione, la linea del tuo riposo, le lucciole e l'eventuale stella."),
    ("p", "**Con il casco.** Se nel Respiro indossi anche il casco, prima della sessione c'è la taratura del giorno e durante il gioco l'EEG viene solo registrato. Il rapporto completo mostra allora, sotto il battito, le onde della nuca e della fronte (Delta, Theta, Alfa, Beta) ogni 30 secondi rispetto all'ascolto, con in grigio i momenti disturbati, e alcune misure: l'Alfa della nuca e la sua frequenza, la Theta della fronte, il rapporto Theta/Alfa come segno di sonnolenza e, con la luna che guida, la differenza dell'Alfa fra espirazione e inspirazione. Gli studi sul respiro lento non sono concordi (in alcuni l'Alfa sale, in altri scende): il rapporto confronta la sessione solo con il suo ascolto e non dà giudizi."),
    ("p", "**Come leggere il paesaggio.** Il riferimento è il tuo battito di riposo, oppure l'ascolto finché il "
          "riposo non è noto. Il vento quasi non si sente quando il battito è uguale al tuo riferimento o più "
          "basso, e cresce di un poco per ogni battito al minuto in più, fino al massimo a 12 battiti sopra; lo "
          "stagno fa il contrario. Il vento si vede anche nelle canne sulla riva, che si piegano e oscillano. Il "
          "paesaggio usa la media del battito dell'ultimo respiro, cioè degli ultimi 10 secondi, perché il "
          "battito sale a ogni inspirazione e scende a ogni espirazione: quando provi qualcosa (sciogliere le "
          "spalle, espirare più a lungo, lasciar andare un pensiero) aspetta 10-20 secondi prima di guardarne "
          "l'effetto. La curva rossa nel pannello in basso mostra invece il battito istante per istante. Le "
          "lucciole sono di due colori. Una lucciola gialla si accende quando il battito scende sotto il valore "
          "più basso degli ultimi 3 minuti, quindi possono arrivare anche a sessione avanzata. Una lucciola "
          "verde, con una nota un po' più grave, si accende quando il battito, dopo una salita, torna giù di "
          "almeno 7 battiti ed è almeno 3 sotto il battito dell'ascolto di quella sessione; ne arriva al massimo "
          "una al minuto. Quando il battito resta al riposo, cioè sulla linea tratteggiata del grafico finale o "
          "al massimo un battito sopra, ogni 20 secondi di fila si accende una piccola stella nel cielo, con il "
          "suono di una campana lontana; le uscite più brevi di 5 secondi non interrompono il conteggio, e le "
          "stelle restano accese fino alla fine. Respira in modo comodo: se trattieni il fiato il battito scende "
          "per qualche secondo e risale quando riprendi, e conta dove resta nel complesso. Le lucciole cominciano "
          "dopo i primi 45 secondi e sono ad almeno 12 secondi l'una dall'altra. Un respiro molto profondo alza "
          "il battito mentre inspiri: il vento può crescere per qualche secondo anche mentre ti stai calmando."),
    ("p", "**La ricerca del respiro.** La luna parte un po' più veloce del respiro di tutti i giorni (la prima "
          "volta da 9 respiri al minuto) e rallenta piano. Poi cerca il respiro che dà a te l'onda più ampia: "
          "prova respiri vicini a quello migliore conosciuto, cambiando il ritmo (fra 4,5 e 7,5 respiri al "
          "minuto, mezzo respiro per volta) oppure la proporzione fra inspirazione ed espirazione (da uguali fino "
          "a un'espirazione lunga il doppio)."),
    ("p", "Ogni prova dura circa 40 secondi ed è messa fra due tratti del respiro di riferimento, cioè del "
          "migliore conosciuto. L'onda di ogni tratto si misura negli ultimi 30 secondi, perché il cuore impiega "
          "qualche respiro ad adattarsi. Il guadagno di una prova è la sua onda meno la media dei due riferimenti "
          "accanto. Una prova vince se allarga l'onda di almeno 4 battiti, e diventa il nuovo riferimento solo se "
          "vince una seconda volta, nella stessa sessione o in una delle prossime, con un guadagno medio di "
          "almeno 2 battiti. L'onda dello stesso respiro cambia parecchio da un tratto all'altro, e un respiro "
          "più lento dà al battito più tempo per salire e scendere: con una vittoria sola la ricerca inseguirebbe "
          "il caso e scivolerebbe verso il respiro più lento. Se durante una prova il battito medio sale di 4 "
          "battiti sopra il riferimento, la prova si interrompe: quel respiro era faticoso. Le prove si fanno "
          "solo nei primi minuti della sessione, al massimo 4 e non oltre la metà; poi la luna tiene il respiro "
          "migliore fino alla fine, così il battito ha tempo di assestarsi, e la scritta dentro la luna lo dice. "
          "Quando il respiro migliore resta lo stesso per due sessioni di fila, la luna fa al massimo una prova "
          "per sessione. Il gioco ricorda il respiro migliore, le prove fatte e quelle da confermare, e la volta "
          "dopo parte da lì."),
    ("p", "**Perché una ricerca personale, e perché il premio segue l'onda.** Ogni persona ha il suo ritmo di "
          "risonanza, negli adulti di solito fra 4,5 e 6,5 respiri al minuto (Shaffer e Meehan, 2020); il modo di "
          "cercarlo, con riferimenti e prove alterni, è una scelta di questo gioco. L'onda risponde a ogni respiro, "
          "quindi il premio arriva subito quando il respiro funziona; il battito medio invece in una sessione cambia "
          "poco (Shao et al., 2024), e per questo il gioco non lo usa come premio. Le ragioni, con gli studi, sono nel "
          "capitolo 8."),
    ("img", "21_respiro_onda.png", "Respiro: dentro la luna il commento sul respiro appena finito, l'alone dorato del premio, il battito "
            "(rosso) e le barre dell'onda per ogni respiro."),
    ("p", "Alla fine i numeri dicono per quanti minuti hai respirato con la luna, il battito all'ascolto e "
          "nell'ultimo minuto, di quanti battiti il battito è salito e sceso in media a ogni respiro (accanto, "
          "quanto di solito) e quante lucciole si sono accese, l'agitazione prima e dopo e, se c'è stato, il "
          "tempo del recupero; a destra un grafico mostra il battito della sessione. Il riquadro «Che cosa vuol "
          "dire» li spiega: se il battito è sceso, come era cambiato nelle sessioni precedenti, se l'onda è stata "
          "più o meno ampia del solito, quanti respiri hanno avuto il premio, quali respiri sono stati provati e "
          "quale è il migliore finora. Se dalla fascia sono arrivati troppo pochi battiti, il riquadro comincia "
          "dicendolo."),
    ("img", "22_respiro_fine.png", "La fine del Respiro con il riquadro «Che cosa vuol dire»."),
    ("nota", "Respirare col naso senza forzare. Se gira la testa, tornare a respirare liberamente. Il Respiro non "
             "sostituisce i farmaci o le cure per il cuore: se il battito è molto veloce senza motivo, con dolore al "
             "petto, fiato corto o svenimenti, serve un medico."),
    ("h1", "8. Le basi scientifiche dei giochi"),
    ("p", "Questo capitolo spiega, gioco per gioco, che cosa misura Ryōkan, perché ha scelto proprio quella misura, che "
          "cosa ne dicono gli studi e quali parti sono invece scelte fatte per questo gioco. I paragrafi che cominciano "
          "con «Che cosa dicono gli studi» riportano risultati pubblicati, con l'autore e l'anno; quelli che cominciano "
          "con «Scelte di progetto» descrivono regole e numeri decisi per il gioco, che nessuno studio ha messo alla "
          "prova. I riferimenti completi sono in fondo alla guida, in «Esempi di letteratura di riferimento»."),
    ("h2", "Che cosa misura il gioco e che cosa non può dire"),
    ("p", "Ryōkan registra due segnali: l'attività elettrica del cervello raccolta dagli elettrodi del casco (EEG) e il "
          "battito del cuore trasmesso dalla fascia. Da questi segnali calcola pochi numeri e li confronta, momento per "
          "momento, con quelli del riposo all'inizio della stessa partita. Il premio dice soltanto che un numero si è "
          "spostato nella direzione voluta rispetto a quel riposo. Non dice che stai meditando, che sei concentrato in "
          "senso assoluto o che il cervello e il cuore stanno bene. Ryōkan non è un dispositivo medico: non fa diagnosi, "
          "non cura, e i suoi numeri non si possono confrontare con quelli di un EEG o di un elettrocardiogramma "
          "clinici, né con quelli di un'altra persona."),
    ("p", "Il neurofeedback si basa sull'apprendimento per rinforzo: se uno stato del cervello viene premiato subito, "
          "con il tempo diventa più facile ritrovarlo (Sitaram et al., 2017). Che questo apprendimento porti benefici "
          "fuori dalla sessione è invece discusso. In molti studi chi riceve un premio finto, che non segue il proprio "
          "cervello, migliora quasi quanto chi riceve quello vero, e una parte dell'effetto sembra venire da "
          "aspettative, motivazione e dal fatto stesso di fermarsi in silenzio (Thibault e Raz, 2017). Per questo un "
          "gruppo ampio di ricercatori chiede che gli studi confrontino il premio vero con uno finto e descrivano con "
          "precisione che cosa hanno misurato (Ros et al., 2020). Ryōkan non è stato provato in uno studio di questo "
          "tipo; la prova di onestà della modalità sviluppatore (capitolo 11) permette però a ciascuno un piccolo "
          "controllo dello stesso genere sulle proprie partite."),
    ("h2", "Il segnale EEG e come il gioco lo pulisce"),
    ("p", "L'EEG è fatto di oscillazioni sovrapposte. Si descrivono con la frequenza, cioè quante volte oscillano in "
          "un secondo (hertz, Hz), e si raggruppano in bande: la Theta fra 4 e 8 Hz, l'Alfa fra 8 e 12 Hz, la Beta "
          "sopra i 13 Hz. La potenza di una banda dice quanto è forte quell'oscillazione in un tratto di segnale. Ogni "
          "quarto di secondo il gioco calcola la potenza delle bande sull'ultimo secondo di segnale e la esprime in "
          "scala logaritmica, così un raddoppio conta allo stesso modo sia quando l'onda è debole sia quando è forte."),
    ("p", "**Bande personali.** La frequenza a cui l'Alfa è più forte, il picco Alfa, cambia da persona a persona, di "
          "solito fra 8 e 12 Hz, e cambia anche con l'età. Klimesch (1999) propone per questo di non usare bande fisse "
          "ma di costruirle attorno al picco di ciascuno. Nei primi 30 secondi del riposo il gioco cerca il picco su "
          "O1, O2 e Pz dopo aver tolto l'andamento di fondo dello spettro, cioè il calo regolare della potenza "
          "dell'EEG al crescere della frequenza, come propongono Donoghue et al. (2020), e lo accetta solo se sporge in "
          "modo chiaro. Da lì l'Alfa va da 2 Hz sotto il picco a 2 Hz sopra, la Theta della nuca da 6 a 3 Hz sotto il "
          "picco (non sotto 3,5 Hz) e la Theta della fronte da 4 Hz a 2 Hz sotto il picco (al massimo 8 Hz). Senza un "
          "picco chiaro restano le bande 8-12, 4-7 e 4-8 Hz. Il principio viene dalla letteratura; i limiti precisi "
          "delle bande sono un adattamento scelto per il gioco."),
    ("p", "**Il confronto con il riposo.** Tornano spesso due strumenti statistici. La deviazione standard misura "
          "quanto i valori del riposo si allontanano di solito dalla loro media; il punteggio z dice di quante "
          "deviazioni standard un valore si trova sopra o sotto la media del riposo, e permette di sommare misure "
          "diverse sulla stessa scala. Un quantile è il valore sotto il quale cade una certa quota dei momenti del "
          "riposo: il quantile 0,70 è più alto del 70% di quei momenti. Il riferimento è sempre il riposo della stessa "
          "partita, a occhi aperti, perché il segnale cambia da un giorno all'altro e da una persona all'altra più di "
          "quanto cambi con lo stato della mente."),
    ("p", "**Gli artefatti.** Molto di ciò che arriva agli elettrodi non viene dal cervello. Gli ammiccamenti e i "
          "movimenti degli occhi producono onde lente, fra 0,5 e 6 Hz, che cadono proprio nella banda Theta; i muscoli "
          "di mascella e fronte producono attività rapida, qui misurata fra 25 e 45 Hz; la testa che si muove sposta "
          "gli elettrodi sulla pelle. Il gioco riconosce questi disturbi con le soglie della taratura del giorno (metà "
          "della risposta di ciascun gesto), con il giroscopio e l'accelerometro della scheda e con il limite di "
          "saturazione, e nei quarti di secondo disturbati non misura e non premia. Nella Lanterna le cautele sono "
          "maggiori, perché un ammiccamento su Fz e FCz potrebbe sembrare Theta: AF7 e AF8, sopra gli occhi, fanno da "
          "sentinelle, e se il ronzio di rete su Fz o FCz cresce di oltre 4 volte rispetto al riposo, segno che il "
          "contatto peggiora, il premio si sospende."),
    ("p", "**Che cosa permette la scheda.** La Knight Board usa elettrodi secchi e un solo riferimento, la pinza al "
          "lobo. Senza gel il contatto con la pelle è meno stabile e il segnale è più rumoroso di quello di un EEG di "
          "laboratorio. Il gioco ne tiene conto confrontando ogni misura con il riposo della stessa partita invece che "
          "con valori pubblicati, che con questa scheda non varrebbero."),
    ("p", "**Scelte di progetto: media di 3 secondi e soglie che salgono.** Da un secondo all'altro la potenza "
          "stimata su una finestra breve cambia quasi a caso, e un premio che seguisse il singolo istante si "
          "accenderebbe e spegnerebbe di continuo. Il premio guarda quindi la media degli ultimi 3 secondi di segnale "
          "pulito, e dopo un disturbo riparte solo quando almeno metà di quei 3 secondi è pulita; in cambio la "
          "risposta arriva con qualche secondo di ritardo. Le soglie seguono il principio del rinforzo graduale "
          "descritto per il neurofeedback (Sitaram et al., 2017): si premia ciò che va un po' meglio del riposo e si "
          "alza l'asticella quando il premio diventa troppo facile. Ogni ripresa ha un pavimento, un quantile del "
          "riposo lisciato allo stesso modo, che cresce da una ripresa all'altra secondo il livello. La soglia parte "
          "dal più alto fra il pavimento e la soglia raggiunta nella ripresa precedente; durante la ripresa può solo "
          "salire, quando negli ultimi 30 secondi il premio è arrivato più spesso dell'obiettivo (55% del tempo nel "
          "Temari, 65% nella Lanterna) di almeno 15 punti, e non scende mai. I quantili, gli obiettivi, i 3 secondi e "
          "i passi di salita sono stati regolati su registrazioni di prova fatte durante lo sviluppo: sono punti di partenza ragionevoli, non valori ottimali."),
    ("h2", "Temari: l'Alfa della nuca"),
    ("p", "**Che cosa misura.** La potenza Alfa media di O1, O2 e Pz, nella banda personale. Il premio arriva quando "
          "la media degli ultimi 3 secondi supera la soglia e il rapporto fra la Theta e l'Alfa della nuca resta sotto "
          "il valore che durante il riposo veniva superato solo nel 20% dei momenti."),
    ("p", "**Che cosa dicono gli studi.** L'Alfa della nuca è più forte nella veglia rilassata e cala quando gli "
          "occhi si aprono e il cervello elabora ciò che vede (Barry et al., 2007), o quando l'attenzione si impegna "
          "su stimoli esterni o su un compito (Foxe e Snyder, 2011; Klimesch, 1999). Negli studi sulla meditazione di "
          "consapevolezza (mindfulness) si trovano più spesso Alfa e Theta più alte che a riposo, anche se non in tutti "
          "e con metodi molto diversi fra loro (Lomas et al., 2015); già i primi studi sullo zazen descrivevano "
          "un'Alfa che cresce a occhi aperti nei praticanti esperti (Kasamatsu e Hirai, 1966). Nel passaggio dalla "
          "veglia al sonno, invece, l'Alfa cala e la Theta sale (Klimesch, 1999)."),
    ("p", "**Che cosa la misura non distingue.** L'Alfa che sale non è un segno specifico di quiete. Sale molto "
          "chiudendo gli occhi (Barry et al., 2007), e il riposo di riferimento è a occhi aperti: con gli occhi chiusi "
          "il premio arriverebbe senza alcun cambiamento della mente, perciò si gioca con gli occhi aperti e lo sguardo "
          "morbido. Sui pensieri che vagano gli studi non sono concordi: in alcuni, a occhi chiusi e con l'attenzione "
          "sul respiro, la mente che vaga abbassa l'Alfa e alza la Theta (Braboszcz e Delorme, 2011; Rodriguez-Larios "
          "e Alaerts, 2021), in un altro, con principianti, alza l'Alfa (Rodriguez-Larios et al., 2021). Il premio del "
          "Temari non sa quindi distinguere una quiete vigile da un rilassamento distratto, né dalla prima sonnolenza "
          "finché questa non alza la Theta."),
    ("p", "**Scelte di progetto.** Il freno per la sonnolenza usa il rapporto fra Theta e Alfa e non la Theta da "
          "sola: nella meditazione crescono spesso tutte e due (Lomas et al., 2015), e un freno sulla sola Theta "
          "fermerebbe proprio i momenti riusciti, mentre il rapporto sale quando la Theta cresce e l'Alfa cala, come "
          "nella sonnolenza. Il valore del freno, il 20% più alto del riposo, è una scelta. La palla non si muove e "
          "cambia colore lentamente, e neve, albero e vento si muovono poco e piano, perché le cose in movimento nel "
          "campo visivo abbassano l'Alfa della nuca: un paesaggio che si agitasse quando l'Alfa è bassa potrebbe "
          "abbassarla ancora di più. Per questo il segnale principale è il suono. Nel riposo e nelle pause il "
          "paesaggio resta sempre uguale, così il riferimento si misura con lo stesso stimolo."),
    ("h2", "Lanterna: l'indice di concentrazione"),
    ("p", "Nella Lanterna concentrarsi vuol dire restare su un compito mentale silenzioso invece di scivolare nella "
          "calma, nella sonnolenza o nei pensieri che vagano. Il gioco lo misura con un indice che combina due "
          "segnali, entrambi espressi in punteggi z rispetto al riposo della stessa partita:"),
    ("nota", "indice = peso dell'Alfa × (− z dell'Alfa della nuca) + peso della Theta × (z della Theta della fronte "
             "− z della Theta della nuca)"),
    ("p", "La prima parte cresce quando l'Alfa della nuca (O1, O2, Pz) scende sotto il riposo; la seconda quando la "
          "Theta di Fz e FCz sale più di quella della nuca. Il premio arriva quando la media degli ultimi 3 secondi "
          "dell'indice supera la soglia, purché la Theta della nuca non superi di una deviazione standard il riposo "
          "(il freno per la sonnolenza), fronte e nuca siano pulite, AF7 e AF8 non vedano ammiccamenti, non ci sia "
          "sforzo di muscoli e il contatto della fronte regga."),
    ("p", "**Che cosa dicono gli studi sull'Alfa.** L'Alfa della nuca cala quando la mente si impegna. Secondo "
          "Klimesch (1999) la sua parte più rapida cala in particolare con i compiti di memoria semantica, quelli che "
          "lavorano sul significato delle parole, come cercare parole o elementi di una categoria; secondo Foxe e "
          "Snyder (2011) l'Alfa funziona come un filtro, che sale sulle aree che devono ignorare ciò che arriva dai "
          "sensi e scende dove l'elaborazione è in corso. Con l'attenzione rivolta all'interno, però, l'Alfa "
          "posteriore può anche salire (Benedek et al., 2014; Magosso et al., 2019), e il calcolo a mente tende a "
          "farla salire: per questo il gioco consiglia parole o categorie e sconsiglia il conto all'indietro."),
    ("p", "**Che cosa dicono gli studi sulla Theta.** La Theta frontale mediana, l'onda di 4-8 Hz che compare sopra "
          "la fronte al centro, nasce nella corteccia prefrontale mediale (Ishii et al., 1999) e cresce con lo sforzo "
          "mentale e con la memoria di lavoro, cioè la capacità di tenere a mente qualcosa per pochi secondi mentre lo "
          "si usa (Klimesch, 1999; Mitchell et al., 2008). Cresce anche nella meditazione che raccoglie l'attenzione "
          "su un oggetto (Aftanas e Golocheikine, 2001; Kubota et al., 2001), e Brandmeyer e Delorme (2020) l'hanno "
          "usata come neurofeedback per allenare questo tipo di meditazione. Non in tutte le persone è ben visibile "
          "(Mitchell et al., 2008). La Theta che sale su tutta la testa, soprattutto dietro, accompagna invece la "
          "sonnolenza e i pensieri che vagano (Braboszcz e Delorme, 2011; Rodriguez-Larios e Alaerts, 2021): per "
          "questo l'indice conta solo la Theta che sale davanti più che dietro, e il freno usa la Theta della nuca."),
    ("p", "**Misure provate e lasciate fuori.** L'indice di impegno, il rapporto fra la Beta e la somma di Alfa e "
          "Theta su Cz e Fz (Pope et al., 1995), nelle registrazioni di prova non distingueva il compito dal riposo, e "
          "il gioco lo registra soltanto. Il rapporto fra Theta e Beta usato nei protocolli di neurofeedback per il "
          "disturbo da deficit di attenzione e iperattività (ADHD) ha un valore discusso anche come segno di quel "
          "disturbo (Arns et al., 2013), e nelle registrazioni di prova saliva durante i compiti invece di scendere. "
          "Gli ammiccamenti aumentano sia con lo sforzo di cercare parole sia con la mente che vaga (Smilek et al., "
          "2010), quindi non possono fare da premio e servono solo a riconoscere i disturbi. La potenza fra 12 e 15 Hz "
          "su Cz, il ritmo sensomotorio di altri protocolli, nelle registrazioni di prova non aveva un picco proprio e "
          "seguiva l'Alfa."),
    ("p", "**Scelte di progetto: i pesi personali.** All'inizio le due parti pesano uguale, perché sono i due segni "
          "di impegno mentale più citati negli studi su gruppi di persone e nessuno dei due vale per tutti. Le misure "
          "EEG che seguono meglio l'attenzione cambiano però da persona a persona: lo mostrano, per esempio, Fahimi et "
          "al. (2017) in bambini con ADHD, e il gioco ne riprende il principio, non il metodo. A ogni prova del compito "
          "di 30 secondi, e a ogni blocco della prova dei compiti, il gioco misura di quante deviazioni standard l'Alfa "
          "della nuca è scesa e la parte Theta è salita rispetto al riposo. Le risposte si sommano di partita in "
          "partita, pesate per i secondi di segnale pulito, e la stima di ciascuna parte viene tirata verso una "
          "risposta di partenza uguale per le due, che conta come due minuti di prove: con poche prove i pesi restano "
          "quasi alla pari. Il peso dell'Alfa è 0,5 più la differenza fra le due stime, e nessuna parte scende sotto "
          "0,2. Le prove con la Theta della nuca alta, segno di sonnolenza, non contano, e il gioco usa le ultime 30 "
          "risposte. Tutti questi numeri sono scelte."),
    ("p", "**Limiti.** Le due parti dell'indice hanno significati che gli studi non danno per certi, e l'Alfa della "
          "nuca scende anche quando si guarda intorno: il gioco tiene fermo lo sguardo sulla lanterna e sospende il "
          "premio con i movimenti degli occhi, ma non può escludere ogni effetto visivo. La Theta della fronte è "
          "piccola, e con elettrodi secchi è vicina per frequenza e per posizione ai disturbi degli occhi. Lo z si "
          "calcola su circa 30 secondi di riposo, che danno una stima approssimata della sua variabilità. L'indice è "
          "stato scelto analizzando le registrazioni di prova fatte durante lo sviluppo; con altre persone e altri compiti può "
          "rispondere in modo diverso, ed è per questo che i pesi si adattano."),
    ("h2", "Respiro: l'onda del battito"),
    ("p", "**Che cosa misura.** La fascia trasmette il battito al minuto e, se li misura, gli intervalli fra un "
          "battito e l'altro (intervalli RR, in millisecondi). Da questi il gioco ricava l'onda del battito di ogni "
          "respiro, cioè la differenza fra il battito più alto e il più basso di quel respiro, e la coerenza: la quota "
          "della variazione del battito negli ultimi due respiri che segue un'onda regolare con il periodo del respiro, "
          "tolta la deriva lenta (da 0 a 1; qui la parola indica questa misura, non gli indici di coerenza di altri "
          "programmi). Il premio arriva per ogni respiro in cui l'onda raggiunge l'onda abituale e la coerenza è almeno "
          "0,7. Quando gli intervalli sono veri, il rapporto finale calcola anche la RMSSD, la radice della media dei "
          "quadrati delle differenze fra intervalli successivi: una misura che gli studi usano spesso per l'azione del "
          "nervo vago sul cuore, e che non entra nel premio."),
    ("p", "**Che cosa dicono gli studi.** L'onda del battito che segue il respiro si chiama aritmia sinusale "
          "respiratoria (RSA). Respirando lentamente, intorno ai 6 respiri al minuto, il ritmo del respiro coincide con "
          "quello dei riflessi che regolano la pressione del sangue e l'onda diventa molto più ampia: è la risonanza su "
          "cui si basa il biofeedback della variabilità del battito (Lehrer e Gevirtz, 2014; Lehrer et al., 2000). Il "
          "ritmo di risonanza cambia da persona a persona, negli adulti di solito fra 4,5 e 6,5 respiri al minuto, e "
          "il metodo consigliato per trovarlo mette fra i criteri principali proprio l'ampiezza fra il battito più alto "
          "e il più basso e la sincronia fra battito e respiro (Shaffer e Meehan, 2020), le due misure che il gioco "
          "premia. Allenamenti di più settimane con questo biofeedback si accompagnano a una riduzione di stress e "
          "ansia riferiti (Goessl et al., 2017) e, in 58 studi controllati, a effetti da piccoli a moderati, più "
          "ampi per ansia, depressione e rabbia (Lehrer et al., 2020)."),
    ("p", "**Che cosa non succede in una sessione.** Durante una sessione il respiro lento fa salire in modo netto la "
          "RMSSD (Laborde et al., 2022; You et al., 2021), ma il battito medio cambia poco: secondo una meta-analisi "
          "non scende in modo significativo durante la pratica e scende di poco dopo gli interventi, che spesso durano "
          "più sessioni (Shao et al., 2024). Per questo il battito medio non fa da premio, e paesaggio, lucciole e "
          "stelle sono uno specchio e un incoraggiamento. Sulla proporzione fra inspirazione ed espirazione i "
          "risultati sono discordi: un'espirazione più lunga ha aumentato la variabilità del battito e il senso di "
          "rilassamento in uno studio (Van Diest et al., 2014), non ha cambiato battito e variabilità in due studi più "
          "recenti a 6 respiri al minuto (Meehan e Shaffer, 2024) e non ha fatto differenza sull'ansia in un "
          "allenamento di dodici settimane (Birdee et al., 2023). Il gioco la tratta quindi come una cosa da provare "
          "su di sé, fra espirazione uguale all'inspirazione e lunga il doppio."),
    ("p", "**Che cosa la misura non distingue.** L'ampiezza dell'onda dipende dall'azione del nervo vago, ma anche "
          "da quanto lentamente e profondamente si respira (Grossman e Taylor, 2007): un'onda più ampia non vuol dire "
          "da sola un sistema nervoso più calmo, e un respiro molto profondo la allarga per ragioni meccaniche. La "
          "soglia di coerenza premia il respiro regolare che segue la luna più del respiro forzato. Con le fasce che "
          "mandano solo il battito al minuto, già mediato su più battiti, l'onda risulta più piccola del vero e la "
          "RMSSD non è attendibile (capitolo 2)."),
    ("p", "**Scelte di progetto.** L'onda abituale è la mediana delle ultime cinque sessioni; nei giorni in cui "
          "l'onda è più bassa il premio va ai respiri migliori della sessione, quelli sopra la mediana degli ultimi "
          "dodici. La soglia di coerenza 0,7 sta fra i valori osservati nelle sessioni di prova seguendo la luna "
          "(0,8-0,95) e respirando liberamente (0,3-0,5). La ricerca del respiro alterna tratti di 40 secondi del "
          "respiro migliore conosciuto e di un respiro vicino, e cambia riferimento solo dopo due vittorie: è una "
          "versione abbreviata dei protocolli standard, che provano ogni ritmo per circa due minuti, e la sua "
          "affidabilità non è stata verificata. Anche le prove sulla stabilità del ritmo di risonanza nel tempo sono "
          "ancora scarse (Shaffer e Meehan, 2020)."),
    ("p", "**Il paesaggio e il battito di riposo.** Il paesaggio confronta il battito medio degli ultimi 10 secondi "
          "con il tuo battito di riposo, la mediana degli ascolti delle sessioni in cui ti sentivi calmo. Il gioco usa "
          "la mediana di più giorni perché il battito a riposo cambia da un giorno all'altro con il sonno, la "
          "stanchezza o l'attività fisica, e per seguire lo stato di una persona si consigliano medie di più giorni "
          "invece di valori singoli (Buchheit, 2014). Le regole di lucciole e stelle, un nuovo minimo degli ultimi 3 "
          "minuti, un ritorno giù di 7 battiti dopo una salita, 20 secondi di fila al riposo, sono scelte di progetto "
          "tarate su poche sessioni di prova; una lucciola può accendersi anche per le oscillazioni "
          "spontanee del battito."),
    ("p", "**Come leggere il risultato.** Il confronto fra il battito dell'ascolto e quello dell'ultimo minuto va "
          "letto con prudenza: chi comincia agitato tende a vedere il battito scendere stando seduto fermo, con o "
          "senza respiro guidato. Per la singola sessione dice di più il voto di agitazione prima e dopo; nel tempo "
          "conta se l'agitazione di partenza cambia nelle settimane, che è anche ciò che misurano gli studi sugli "
          "allenamenti."),
    ("h2", "Che cosa allena ogni gioco e come capire se funziona"),
    ("p", "Il premio confronta ogni momento con il tuo riposo di quel giorno, e la soglia si adatta: un premio "
          "frequente da solo dice poco. Contano di quanto la misura supera il riposo dentro una partita e come cambia "
          "questo guadagno nel tempo, insieme a come ti senti, che il gioco chiede con il voto prima e dopo."),
    ("tab", [
        "Gioco",
        "Che cosa allena",
        "Segno in una partita",
        "Segno nel tempo",
    ], [
        [
            "Temari",
            "la quiete vigile: mente calma ma sveglia",
            "l'Alfa della nuca sale sul riposo in ogni ripresa, di più nelle ultime; il freno per la sonnolenza "
            "interviene poco",
            "nelle settimane il guadagno sul riposo cresce, o la palla si colora prima nella ripresa; il voto di calma "
            "dopo la partita sale",
        ],
        [
            "Lanterna",
            "restare su un compito mentale",
            "l'indice sale sul riposo, l'Alfa della nuca scende, poca sonnolenza",
            "il guadagno cresce o arriva prima; la prova del compito risponde più spesso in modo chiaro",
        ],
        [
            "Respiro",
            "calmarsi con il respiro",
            "molti respiri con l'onda ampia e regolare; l'agitazione dopo è più bassa che prima",
            "l'agitazione di partenza scende nelle settimane; l'onda abituale resta stabile o cresce; il respiro "
            "migliore si stabilizza",
        ],
    ], [2.4, 3.8, 5.2, 5.2]),
    ("p", "Un andamento si legge su molte partite, giocate possibilmente alla stessa ora e in condizioni simili: il "
          "segnale cambia con il sonno, il caffè, il contatto degli elettrodi e il livello scelto, e una partita sola "
          "dice poco. Il confronto dell'«Andamento» nel Diario, ultime cinque partite contro le cinque precedenti, è "
          "una prima indicazione e non una prova. Anche un premio che cresce va letto con prudenza: può crescere "
          "perché si impara, ma anche perché quel giorno il riposo era più agitato e superarlo era più facile. Quello "
          "che si allena è riconoscere e ritrovare uno stato. Gli studi sui programmi di allenamento della mente non "
          "mostrano miglioramenti di attenzione, memoria o intelligenza nella vita di tutti i giorni (Melby-Lervåg et "
          "al., 2016; Simons et al., 2016), e per il neurofeedback la stessa domanda resta aperta (Thibault e Raz, "
          "2017)."),
    ("h2", "Limiti comuni ai tre giochi"),
    ("ul", [
        "Soglie, freni, pesi e regole dei premi sono stati regolati su registrazioni di prova fatte durante lo sviluppo e non sono ancora stati verificati su un gruppo di persone.",
        "La scheda usa elettrodi secchi e un solo riferimento, e il suo segnale non è stato confrontato con un EEG di "
        "laboratorio registrato nello stesso momento.",
        "Gli artefatti sono riconosciuti con soglie semplici: qualche disturbo piccolo può passare, e qualche tratto "
        "pulito può essere scartato.",
        "Il legame fra le misure scelte e la quiete, la concentrazione o la calma è documentato negli studi su gruppi "
        "di persone, ma nessuna misura è specifica: lo stesso cambiamento può avere cause diverse in persone diverse.",
        "Ryōkan non è stato provato in uno studio controllato, e l'efficacia del neurofeedback fuori dalla sessione "
        "è ancora discussa.",
    ]),
    ("h1", "9. I disturbi durante il gioco"),
    ("p", "Quando il gioco vede un disturbo, quel quarto di secondo non viene misurato né premiato. Durante la "
          "ripresa non compare nessun avviso, per non distrarre; nella pausa il gioco dice quanto tempo è andato "
          "perso e per quale disturbo soprattutto. Basta tornare alla calma e all'immobilità."),
    ("tab", [
        "Disturbo",
        "Che cosa ha visto il gioco",
    ], [
        [
            "un elettrodo non tocca",
            "il segnale ha raggiunto il limite della scheda",
        ],
        [
            "testa in movimento",
            "il giroscopio della scheda ha sentito un movimento",
        ],
        [
            "postura cambiata",
            "la testa si è inclinata di più di 12 gradi rispetto al riposo",
        ],
        [
            "muscoli tesi",
            "attività muscolare (25-45 Hz) su metà degli elettrodi o più",
        ],
        [
            "fronte o mascella tese",
            "attività muscolare su un elettrodo",
        ],
        [
            "occhi in movimento",
            "onde lente (0,5-6 Hz) tipiche di ammiccamenti e movimenti degli occhi; nella Lanterna anche quelle "
            "viste solo da AF7 e AF8",
        ],
        [
            "contatto della fronte (Lanterna)",
            "il ronzio di rete su Fz o FCz è salito di oltre 4 volte rispetto al riposo",
        ],
    ], [5.0, 11.6]),
    ("h1", "10. I dati salvati"),
    ("h2", "Il diario"),
    ("p", "Il pulsante «Diario» della schermata iniziale raccoglie le partite della persona che gioca. Le partite "
          "di prova senza casco e le sessioni di Respiro più brevi di un minuto non compaiono."),
    ("img", "diario.png", "Il diario: partite una per una, calendario del mese e andamento"),
    ("ul", [
        "«Partite» mostra una partita alla volta, divisa per gioco (Temari, Lanterna, Respiro): data, durata, i "
        "risultati e la spiegazione della schermata finale, il grafico del premio ripresa per ripresa o del "
        "battito. Le frecce, anche quelle della tastiera, passano alla partita precedente o successiva. "
        "«Rapporto completo» apre il rapporto dettagliato salvato con la partita.",
        "Sotto il grafico c'è un campo per una nota personale (per esempio «poco sonno», «dopo cena»): si salva "
        "con il pulsante, con Invio o passando a un'altra partita, e resta nel file della partita.",
        "«Calendario» mostra il mese con un pallino colorato per ogni gioco nei giorni in cui hai giocato, e il "
        "conto del mese. Un clic su un giorno elenca le sue partite; un clic su una partita la apre.",
        "«Andamento» mette in fila le ultime venti partite di un gioco: per Temari e Lanterna la quota di tempo "
        "con il premio, per Respiro quanto è cambiato il battito dall'ascolto all'ultimo minuto. Sotto, i voti "
        "dati prima e dopo. Un andamento si legge su molte partite: una sola dice poco.",
    ]),
    ("p", "Tutto finisce nella cartella dei dati, **Documenti\\Ryokan\\dati** se non ne hai scelta un'altra, in "
          "una sottocartella per persona. Le prove con il segnale simulato o rigiocato vanno in cartelle con "
          "«-simulate» e non si mescolano ai dati veri. Il pulsante «Apri la cartella dei dati» delle "
          "Impostazioni la apre."),
    ("tab", [
        "Percorso",
        "Contenuto",
    ], [
        [
            "<persona>\\ryokan-temari\\AAAA-MM-GG\\partita_HHMMSS.csv",
            "Segnale grezzo, righe come la Knight Board (EEG, accelerometro, giroscopio, tempo, marcatori)",
        ],
        [
            "…\\partita_HHMMSS.json",
            "Il contesto: montaggio, elettrodi, pinza, taratura usata, controllo del contatto, livello, soglie e "
            "loro aggiustamenti, risultati di ogni ripresa",
        ],
        [
            "…\\partita_HHMMSS_feedback.csv",
            "Ogni quarto di secondo: fase, misura, soglia, premio, disturbo e motivo, Alfa, Theta, le due parti "
            "dell'indice della Lanterna e l'indice di impegno",
        ],
        [
            "…\\partita_HHMMSS_rapporto.png e .md",
            "Il rapporto: misura e soglia nel tempo, Alfa della nuca e della fronte, ronzio di rete minuto per "
            "minuto",
        ],
        [
            "<persona>\\ryokan-lanterna\\…",
            "Come sopra, per la Lanterna",
        ],
        [
            "<persona>\\ryokan-respiro\\…\\respiro_HHMMSS*",
            "Battito (_battito.csv), intervalli fra i battiti (_rr.csv), EEG se c'era il casco, rapporto",
        ],
        [
            "<persona>\\ryokan-prova-compiti\\…",
            "La prova dei compiti (modalità sviluppatore)",
        ],
        [
            "<persona>\\ryokan-contatto\\…",
            "I controlli del contatto, con il segnale grezzo",
        ],
        [
            "<persona>\\prova-artefatti\\…",
            "Le tarature del giorno",
        ],
        [
            "<persona>\\taratura_artefatti.json",
            "Lo storico delle tarature",
        ],
        [
            "<persona>\\ryokan_progressi.json",
            "Progressi: secondi a colori, punti di ricamo, palle finite, campanelle, minuti di respiro, respiro "
            "migliore, onda abituale, battito all'inizio e alla fine di ogni sessione",
        ],
    ], [7.4, 9.2]),
    ("p", "**Il confronto fronte-nuca.** Il rapporto del Temari mostra quanto l'Alfa della fronte (AF7, AF8) "
          "somiglia a quella della nuca. Se la somiglianza è alta, una parte di ciò che colora la palla potrebbe "
          "venire dagli occhi più che dalla nuca."),
    ("h1", "11. Prova senza casco e modalità sviluppatore"),
    ("p", "**Prova senza casco.** Si sceglie solo con la modalità sviluppatore accesa (Impostazioni, «Per lo sviluppo»). Il gioco genera un segnale finto con un'onda Alfa e qualche ammiccamento. "
          "Tenendo premuto R la mente simulata si calma (l'Alfa cresce), con F si concentra (la Theta e la Beta "
          "della fronte salgono), con S si assopisce (la Theta della nuca sale). Nella taratura simulata i gesti "
          "compaiono da soli a ogni bip; il tasto N li fa «dimenticare», per vedere come il gioco chiede di "
          "ripetere un passo. Serve per vedere come funziona il gioco, o per mostrarlo. Nel Respiro simula l'EEG "
          "(stessi tasti) e sceglie da sola il battito «Simulato (prova)», un battito finto che segue la luna; "
          "con le frecce ↑ e ↓ lo si alza o lo si abbassa, e lasciate lo tengono dov'è. Si può usare anche una fascia vera. «Simulato (prova)» compare solo con la modalità sviluppatore. In alto, al centro della barra, la scritta «PROVA "
          "SENZA CASCO» ricorda che il segnale è finto; nel rigioco di una registrazione la scritta è «RIGIOCO»."),
    ("p", "**Modalità sviluppatore.** Permette di rigiocare registrazioni salvate, di provare quale compito "
          "mentale funziona meglio per te e di controllare se il premio segue davvero la mente. Si attiva nelle "
          "Impostazioni e aggiunge:"),
    ("ul", [
        "**Rigioca una registrazione**: il gioco rilegge una registrazione vera come se fosse in diretta. Nelle "
        "Impostazioni, «Rigioco» sceglie la registrazione: ogni clic passa alla precedente.",
        "**Prova dei compiti**: dalla scelta del gioco, cinque blocchi da 2 minuti guardando la lanterna ferma "
        "(riposo, parole con una lettera, cose di una categoria, numeri all'indietro, di nuovo riposo). Il "
        "rapporto dice quale compito alza di più il tuo indice della Lanterna (calo dell'Alfa della nuca e "
        "Theta della fronte rispetto alla nuca) e, se la differenza è chiara, un pulsante lo imposta come "
        "compito della Lanterna. Mostra anche come si muove la tua Alfa con ciascun compito, e il secondo "
        "riposo dice se il segnale è cambiato durante la prova. Se una parte grande della prova è stata "
        "scartata per ammiccamenti, il rapporto lo dice: contare e cercare parole fa ammiccare di più, e "
        "conviene tenere lo sguardo fermo sulla lanterna o socchiudere gli occhi. Una prova sola è indicativa: "
        "conviene ripeterla in giorni diversi.",
        "**Prova di onestà**: nella partita successiva la palla segue i premi registrati di una partita "
        "precedente, non la tua mente. Alla fine il gioco chiede se la palla ti seguiva davvero. Serve a capire "
        "quanto ci si accorge della differenza; la risposta viene salvata con la partita.",
    ]),
    ("h1", "12. Problemi comuni"),
    ("tab", [
        "Problema",
        "Che cosa fare",
    ], [
        [
            "«Non riesco a collegare la scheda»",
            "Scheda accesa, cavo inserito, nessun'altra app aperta sulla stessa porta (anche il Visualizer "
            "NeuroPawn). Controlla la porta nelle Impostazioni: accanto compaiono quelle trovate. Su Linux: "
            "permesso sulla porta seriale (gruppo dialout).",
        ],
        [
            "Molti elettrodi «non sente i denti» o «saturo»",
            "Sposta i capelli sotto le punte, premi leggermente il casco, aggiungi gel; controlla la pinza "
            "all'orecchio.",
        ],
        [
            "Ronzio alto su quasi tutti gli elettrodi",
            "Stacca il caricatore del portatile, controlla la pinza e i fili nella scheda. Se il controllo del "
            "contatto dice che il ronzio è all'altra frequenza, cambia «Rete 50/60 Hz» nelle Impostazioni.",
        ],
        [
            "Il premio non arriva quasi mai, o quasi sempre",
            "Nelle prime riprese è normale che il premio sia raro: la soglia parte dal tuo riposo. Prova il livello "
            "Facile, o Difficile se arriva sempre. Se molti tratti sono disturbati, rifai la taratura o il "
            "controllo del contatto.",
        ],
        [
            "La fascia Bluetooth non si trova",
            "Bluetooth del computer acceso, fascia indossata e inumidita, nessun'altra app (o telefono) collegata "
            "alla fascia.",
        ],
        [
            "La fascia ANT+ non si trova",
            "Chiavetta inserita prima di premere Inizia; su Windows driver WinUSB installato con Zadig; Garmin "
            "Express e Zwift chiusi. Se compare «Access denied», un altro programma tiene la chiavetta: chiudilo, o "
            "togli e rimetti la chiavetta.",
        ],
        [
            "La chiavetta ANT+ riceve pochi battiti",
            "Controlla il canale Wi-Fi: se è 10, 11 o 12, sposta il router su un canale fra 1 e 5, usa i 5 GHz o "
            "spegni il Wi-Fi mentre giochi (capitolo 2, Fascia cardiaca). Tieni la chiavetta vicina alla fascia.",
        ],
        [
            "La partita si ferma: «Il segnale si è interrotto»",
            "Controlla il cavo USB e che la scheda sia accesa e carica, poi R per ricollegarla. La partita riprende "
            "da sola quando i dati tornano.",
        ],
        [
            "La finestra non si apre",
            "Windows: avvia «Ryokan (con messaggi).bat» e leggi l'errore, oppure %APPDATA%\\Ryokan\\errori.log. macOS: "
            "Ryokan.command. Linux: avvia Ryokan.sh da un terminale.",
        ],
        [
            "macOS dice che l'applicazione è danneggiata",
            "Vedi il capitolo 3, macOS: comando xattr.",
        ],
        [
            "Niente suono",
            "Volume nelle Impostazioni; i suoni d'ambiente si possono spegnere senza spegnere gli altri.",
        ],
    ], [5.2, 11.4]),
    ("h2", "Segnalare un problema o un'idea"),
    ("p", "«Segnala un problema», in «Come si gioca» e in «Crediti», prepara le informazioni tecniche che servono "
          "allo sviluppatore: versione, sistema, impostazioni e gli ultimi errori del programma, ripuliti da nomi "
          "e cartelle. Il testo si vede per intero prima di uscire dal gioco e non contiene dati delle partite. "
          "Si apre su GitHub (github.com/ryokan-game/ryokan), dove le segnalazioni sono pubbliche e serve un "
          "account, oppure in un'email a ryokan@spaceof.info, oppure si salva in un file."),
    ("p", "Se lo sviluppatore chiede i dati di una partita per capire un problema, nel Diario c'è «Invia allo "
          "sviluppatore». Il gioco spiega che cosa contiene l'archivio, chiede il consenso esplicito e prepara un "
          "file .zip senza nome, note, date e ore; il file si allega a mano a un'email. Le registrazioni EEG e "
          "del battito possono riguardare la salute: i dettagli sono in «Informativa sui dati», nei Crediti. Non "
          "allegare mai file delle partite su GitHub."),
    ("h1", "13. Licenza, crediti e ringraziamenti"),
    ("p", "Ryōkan © 2026 Davide Casciano. Il codice è distribuito con la licenza [PolyForm Noncommercial "
          "1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/): si può usare, studiare, modificare "
          "e condividere per scopi non commerciali (uso personale, studio, ricerca, enti senza scopo di lucro), "
          "citando l'autore. Testi, traduzioni, guida e grafica originale hanno la licenza [Creative Commons "
          "Attribuzione - Non commerciale - Condividi allo stesso modo "
          "4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (CC BY-NC-SA 4.0). Per un uso commerciale "
          "serve il permesso dell'autore. Il codice è stato scritto e rivisto con l'assistenza di LLM (Claude, "
          "Anthropic)."),
    ("p", "Ryōkan funziona con la scheda **NeuroPawn Knight Board**, ideata da NeuroPawn e dal suo fondatore "
          "**Abdallah Alwan**: [www.neuropawn.tech](https://www.neuropawn.tech/), comunità "
          "[Discord](https://discord.gg/Z4nXJreqXu). Ryōkan è un progetto indipendente."),
    ("ul", [
        "Immagini: calligrafia di Ryōkan Taigu e quattro stampe di Utagawa Hiroshige, The Metropolitan Museum "
        "of Art, pubblico dominio (CC0).",
        "Suoni: Jnn (CC BY 2.1 JP), Membeth (CC0), Glaneur de sons (CC BY 3.0), da Wikimedia Commons.",
        "Caratteri: Shippori Mincho e Source Sans 3, SIL Open Font License 1.1.",
        "Librerie: BrainFlow (MIT), pygame-ce (LGPL 2.1), NumPy (BSD), Matplotlib (tipo PSF), Pillow (MIT-CMU), "
        "Bleak (MIT), pySerial (BSD), openant (MIT), pyusb (BSD) e le loro dipendenze; nella versione portatile "
        "anche Python (PSF).",
        "Poesie di Ryōkan (pubblico dominio), tradotte per il gioco.",
    ]),
    ("p", "L'elenco completo, con autori, titoli e collegamenti, è nel file CREDITI_IT.md."),
    ("h2", "Contatti"),
    ("p", 'Per domande, idee e problemi: ryokan@spaceof.info, oppure le segnalazioni su GitHub (github.com/ryokan-game/ryokan); dal gioco, con «Segnala un problema» (capitolo 12).'),
    ("h2", "Esempi di letteratura di riferimento"),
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
