# Ryōkan 良寛

Giochi di quiete e di attenzione con la mente e col cuore, nel villaggio del monaco Ryōkan. Per la scheda EEG NeuroPawn Knight Board e una fascia cardiaca da petto.

**NeuroPawn Knight Board**: <https://www.neuropawn.tech/> · comunità: <https://discord.gg/Z4nXJreqXu>

- **Temari** (quiete): il temari è una palla ricamata a mano. Resta ferma sull'orizzonte e si colora finché l'Alfa della nuca (O1, O2, Pz) resta alta rispetto al tuo riposo; la neve e il vento si quietano insieme alla mente.
- **Lanterna** (concentrazione): una lanterna di carta ferma al centro si accende mentre la mente resta su un piccolo compito silenzioso, cioè quando l'Alfa della nuca scende e la Theta della fronte sale più di quella della nuca. Il peso delle due misure si adatta a te partita dopo partita. Ogni 15 secondi di buona luce suona una campanella.
- **Respiro** (biofeedback del battito): segui la luna che guida il respiro, oppure cerca da te il modo di calmarti. Con una fascia cardiaca il paesaggio risponde al battito, lucciole e stelle segnano i momenti in cui il cuore rallenta, e alla fine vedi com'è cambiato il battito. Il casco non serve; se lo indossi, il rapporto mostra anche come sono cambiate le onde del cervello durante la sessione.
- **Diario**: le tue partite una per una, un calendario dei giorni di gioco e l'andamento nel tempo, con una nota personale per ogni partita, e la collezione delle palle ricamate.

Interfaccia in italiano, inglese, francese e spagnolo. Funziona su schermi da 800×600 al 4K, in finestra o a
schermo intero (F11). La guida completa è in `Guida_Ryokan_IT.pdf` (in inglese `Ryokan_Guide_EN.pdf`, in francese
`Guide_Ryokan_FR.pdf`, in spagnolo `Guia_Ryokan_ES.pdf`).

## Che cosa è Ryōkan, e che cosa non è

Ryōkan si basa sugli studi pubblicati e dice dove. Ogni gioco premia una misura che la letteratura lega allo stato
che allena: l'Alfa della nuca per la quiete vigile, la Theta della fronte insieme all'Alfa della nuca che scende per
l'attenzione su un compito, l'onda del battito con il respiro lento per il Respiro. La guida cita gli studi per ogni
scelta e dice quando un numero (una soglia, una durata, un peso) è una scelta di progetto e non un risultato.

Non promette più di quanto quegli studi permettono. Non dice di allenare il cervello, di migliorare l'intelligenza,
di curare l'ansia o di insegnare a meditare, e non riassume la sessione in un punteggio di calma o di
concentrazione: gli studi mostrano che la stessa onda può voler dire cose diverse (più Theta può essere attenzione o
sonnolenza). I rapporti confrontano ogni sessione solo con il tuo riposo, spiegano in parole semplici le possibilità
più comuni e lasciano il giudizio a te. I tratti di segnale disturbati da occhi, muscoli e movimenti vengono
riconosciuti ed esclusi, e una prova di onestà (nella modalità sviluppatore) controlla che il premio segua davvero la mente e non il caso. Il gioco
funziona senza internet e le registrazioni restano sul tuo computer.

## Cosa serve

- **Computer**: Windows 10 o 11 a 64 bit, Linux a 64 bit (x86_64) o macOS. Porta USB, schermo da 800×600 in su. Durante il gioco il portatile va usato a batteria (indicazione di NeuroPawn).
- **EEG**: NeuroPawn Knight Board nella variante **IMU** (8 canali e sensore di movimento), casco rigido NeuroPawn (taglie S 48-52, M 52-58, L 58-64 cm), elettrodi a punta secchi, con gel o coppette dorate con pasta, pinza al lobo, cavo USB-C dati. Posizioni: O1, O2, Pz, Cz, Fz, AF7, AF8, FCz (Cz, AF7 e AF8 si possono non montare).
- **Fascia cardiaca** (per il biofeedback del Respiro; senza, la luna guida il respiro senza premio): qualsiasi fascia con il servizio standard Bluetooth del battito (Bluetooth Low Energy), oppure una fascia ANT+ con una chiavetta USB ANT+. Provate in Bluetooth e in ANT+ (chiavetta CooSpo): Polar H10, consigliata perché manda gli intervalli veri fra i battiti, e Magene H303. Con ANT+, se la chiavetta riceve pochi battiti, sposta il Wi-Fi su un canale fra 1 e 5 (vedi la guida).

## Versioni portatili (niente da installare)

- **Windows**: scompatta `Ryokan-1.3.0-windows.zip` (clic destro, «Estrai tutto»), poi doppio clic su `Ryokan.bat`. Se non parte, `Ryokan (con messaggi).bat` mostra l'errore.
- **Linux**: `chmod +x Ryokan-1.3.0-linux-x86_64.run`, poi `./Ryokan-1.3.0-linux-x86_64.run`: si estrae in una cartella e si avvia con `Ryokan.sh`. Per leggere la scheda serve il permesso sulla porta seriale (di solito il gruppo `dialout`).
- **macOS**: scompatta lo zip del tuo processore (`arm64` per i Mac con chip Apple, `x86_64` per quelli Intel) e apri `Ryokan.app`. La prima volta macOS può bloccarlo perché non è firmato: le istruzioni sono in `LEGGIMI-macOS.txt`.

Le impostazioni stanno in `%APPDATA%\Ryokan` su Windows e in `~/.config/ryokan` su Linux e macOS, quindi una
versione nuova le ritrova (la prima volta prende anche quelle di una versione precedente); i dati delle partite in
`Documenti/Ryokan/dati`.

## Versione da riga di comando (Python 3.10 o più recente)

```
cd Ryokan
python -m pip install .        # installa le librerie che mancano (BrainFlow resta alla 5.23.0)
ryokan                         # oppure: python -m ryokan
```

Si può anche avviare senza installare, dalla cartella `Ryokan`: `python -m ryokan`.

## Segnalazioni e contatti

Problemi e idee si segnalano dal gioco (pulsante «Segnalazioni») oppure su
<https://github.com/ryokan-game/ryokan/issues>. Il gioco prepara le informazioni tecniche e non manda mai da solo
i dati delle partite. Contatto: ryokan@spaceof.info.

## Licenza

© 2026 Davide Casciano. Il codice ha la licenza PolyForm Noncommercial 1.0.0 (`LICENSE.txt`): si può usare,
studiare, modificare e condividere per scopi non commerciali. Testi, traduzioni, guide e grafica originale hanno la
licenza CC BY-NC-SA 4.0 (`LICENSE-CC-BY-NC-SA-4.0.txt`). Per un uso commerciale serve il permesso dell'autore.
Risorse e librerie di terzi, con le loro licenze, in `CREDITI_IT.md`.

Ryōkan è un gioco e uno strumento di esplorazione personale, non un dispositivo medico, e non serve a imparare a
meditare: si ispira ai temi delle pratiche di meditazione orientali, ma gli studi EEG sulle diverse pratiche
meditative sono ancora in corso, e il neurofeedback applicato alla meditazione rischia spesso di deviare la pratica.
