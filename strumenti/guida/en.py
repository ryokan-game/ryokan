# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: CC-BY-NC-SA-4.0
"""Content of the English guide (see strumenti/guida_docx.py)."""

TITOLO = "Ryōkan"
SOTTOTITOLO = "Installation and user guide, version 1.3.0"
PAGINA = "page"
RIGHE_FRONTESPIZIO = [
    "Games of stillness and attention with the mind and the heart, in the village of the monk Ryōkan. For the NeuroPawn Knight Board EEG and a chest heart rate sensor.",
    "Davide Casciano, December 2026. Code: PolyForm Noncommercial 1.0.0; texts and guide: CC BY-NC-SA 4.0.",
    "Works with the NeuroPawn Knight Board: [neuropawn.tech](https://www.neuropawn.tech/) · Discord community: "
    "[discord.gg/Z4nXJreqXu](https://discord.gg/Z4nXJreqXu)",
]
FOTO_FRONTESPIZIO = "01_titolo.png"
INDICE_TITOLO = "Contents"
INDICE_AGGIORNA = "Right-click here and choose “Update Field” to show the table of contents."

BLOCCHI = [
    ("h1", "1. What Ryōkan is"),
    ("p", "Ryōkan reads the electrical activity of the brain (the **EEG**, electroencephalogram) with the "
          "NeuroPawn Knight Board and turns it into a game. It is **neurofeedback**: you see and hear, moment by "
          "moment, a measure of your brain, and you learn by trial and error to move it in the direction the game "
          "rewards. The Breath game is instead **biofeedback**: the same thing with a signal from the body, the "
          "heartbeat."),
    ("p", "The name comes from Ryōkan Taigu (1758-1831), a Japanese Zen monk and poet who in his poems tells of "
          "playing ball with the village children. The ball is a **temari**, a hand-embroidered ball, which gives "
          "the first game its name. There are three games:"),
    ("ul", [
        "**Temari (stillness).** Trains a state of alert stillness. The embroidered ball fills with colour when "
        "the Alpha at the back of the head grows, a wave that usually increases when the mind quiets down. Time "
        "in colour embroiders a flower on the ball: the finished balls form a collection.",
        "**Lantern (concentration).** Trains the ability to keep the mind on a task. A paper lantern stands "
        "still in the middle: as long as the mind stays on a small silent task the flame rises, and each "
        "stretch of good light rings a bell.",
        "**Breath.** Helps to calm down with the breath. A moon opens and closes with the rhythm of the breath. "
        "With a heart-rate strap the game rewards the breaths in which the heartbeat rises and falls widely and "
        "steadily together with the breath, and looks for the breath that widens this wave most. The headset is "
        "not needed.",
    ]),
    ("nota", "**Warning.** Ryōkan is a game and a tool for personal exploration, not a medical device: it does not "
             "diagnose or treat. It draws on themes of Eastern meditation practices, but it does not teach "
             "meditation: EEG studies of the different meditation practices are still in progress, and neurofeedback "
             "applied to meditation can divert the practice. It teaches you to recognise and find a state again; "
             "studies do not show that games like these improve attention or intelligence in everyday life "
             "(Melby-Lervåg et al., 2016; Simons et al., 2016)."),
    ("h2", "Words that come up often"),
    ("tab", [
        "Word",
        "What it means, in simple words",
    ], [
        [
            "Alpha",
            "A brain wave of about 8-12 oscillations per second (hertz, Hz). It is usually stronger at the back of "
            "the head when you are relaxed and your gaze is soft; it drops when attention turns outward.",
        ],
        [
            "Theta",
            "A slower wave, 4-8 Hz. On the forehead, in the middle, it rises with mental effort; over the whole "
            "head, especially at the back, it rises with drowsiness and with a wandering mind.",
        ],
        [
            "Beta",
            "Faster waves, here 13-22 Hz, linked to activity and mental effort.",
        ],
        [
            "Engagement index",
            "The ratio between Beta and the sum of Alpha and Theta at the centre of the head (Cz and Fz). In "
            "studies it rises when the mind works on a task; the game only records it (chapter 8).",
        ],
        [
            "µV (microvolt)",
            "Millionths of a volt: the unit in which the electrode signal is measured.",
        ],
        [
            "Threshold",
            "The value the measure must exceed to get the reward. The game chooses it from your rest and raises it "
            "a little in each round (chapter 6).",
        ],
        [
            "Artefact or disturbance",
            "A signal that does not come from the brain: blinks, jaw, head movements, an electrode coming loose. In "
            "disturbed stretches there is no reward.",
        ],
        [
            "Today's calibration",
            "A few guided gestures (blinking, swallowing…) with which the game learns how disturbances look in your "
            "signal today.",
        ],
        [
            "Round",
            "A stretch of play lasting a few minutes. A game usually has 3 rounds with a pause between one and the "
            "next.",
        ],
        [
            "Mains hum",
            "The disturbance from household electric current, at 50 Hz in Europe and 60 Hz in North America. If it "
            "grows on an electrode, that contact is getting worse.",
        ],
        [
            "Heartbeat wave",
            "How much the heartbeat rises when you breathe in and falls when you breathe out, in beats per minute "
            "(for example from 60 to 70 and back: wave 10). Explained in chapter 7, Breath.",
        ],
        [
            "HRV",
            "Heart rate variability: how much the time between one beat and the next changes.",
        ],
        [
            "Alpha peak",
            "The frequency at which your Alpha is strongest, usually between 8 and 12 Hz. The game builds the bands "
            "around this peak.",
        ],
        [
            "Standard deviation, z",
            "The standard deviation says how far the rest values usually lie from the average; z says how many "
            "standard deviations a value lies above or below the average of the rest.",
        ],
        [
            "Quantile",
            "The value below which a given share of the moments of rest falls: the 0.70 quantile is higher than 70% "
            "of those moments.",
        ],
        [
            "RSA",
            "Respiratory sinus arrhythmia: the heart rate rising as you breathe in and falling as you breathe out. "
            "It is the heartbeat wave.",
        ],
        [
            "Resonance",
            "The breathing pace, in adults usually between 4.5 and 6.5 breaths per minute, at which the heartbeat "
            "wave becomes widest.",
        ],
        [
            "RMSSD",
            "A measure of the variability between one beat and the next, in milliseconds, linked to the action of "
            "the vagus nerve. It is computed only with straps that send the true intervals.",
        ],
    ], [4.0, 12.6]),
    ("h1", "2. What you need"),
    ("h2", "Computer"),
    ("ul", [
        "**System**: Windows 10 or 11 64-bit, Linux 64-bit (x86_64) or macOS (Apple or Intel chip). For each "
        "there is a portable version, which does not ask you to install anything (chapter 3); the Windows and "
        "Linux versions have been tested, the macOS one has not. With Python 3.10 or later the game also starts "
        "from the command line (chapter 4).",
        "**Ports**: a USB port for the board (the cable supplied is USB-C at both ends; for a USB-A port you "
        "need an adapter or a suitable cable, as long as it carries data and not only power). For the "
        "heart-rate strap: Bluetooth 4.0 or later (Bluetooth Low Energy), which almost all recent laptops have, "
        "or a second USB port for an ANT+ stick.",
        "**Screen**: from 800×600 upwards; the reference size is 1366×768, and the game has been tested up to "
        "4K.",
        "**Safety**: according to the NeuroPawn documentation the board must not be connected to devices "
        "plugged into the mains while the electrodes are on the head. With a laptop: unplug the charger during "
        "play.",
    ]),
    ("h2", "NeuroPawn board and headset"),
    ("p", "Sources: official documentation (docs.neuropawn.tech) and the manufacturer's website (neuropawn.tech)."),
    ("ul", [
        "**NeuroPawn Knight Board, IMU variant**: 8 EEG channels and a 9-axis motion sensor (accelerometer, "
        "gyroscope, magnetometer) on the board. The game uses the accelerometer and gyroscope to recognise head "
        "movements. The Knight Board without IMU is not supported. On the website the IMU variant is sold as a "
        "separate product: anyone buying the kit should check that they have that one.",
        "**Rigid NeuroPawn headset**, built on the 10-10 system, in three sizes according to head "
        "circumference: small 48-52 cm, medium 52-58, large 58-64. It is rigid, so the positions stay the same "
        "from one session to the next.",
        "**Electrodes**: up to 8. The “Biopotential” kit contains 8 dry spiked electrodes (they pass through "
        "the hair and are used dry), 4 “comfort” electrodes that do not record and serve to balance the headset "
        "(in positions C5, F5, C6 and F6), conductive paste, an ear-lobe clip and the USB-C cable. "
        "Alternatively the spikes can be used with a drop of gel, or the gold cups (sold separately) with paste "
        "or gel; the electrodes must be cleaned afterwards, because dried gel damages the coating.",
        "**Ear-lobe clip**: it is the common reference (the COMM input of the board). In the game you indicate "
        "which ear it is on.",
    ]),
    ("foto2", [
        ("casco_1.jpg", "The mounted headset, seen from above: the board on top of the head, the wires to the electrodes, the "
         "chin strap and the ear-lobe clip."),
        ("casco_3.jpg", "The board fixed on top of the headset, with the coloured wires running down to the electrodes."),
    ]),
    ("foto2", [
        ("casco_4.jpg", "The headset seen from the side: the electrode spikes stick out inside the shell."),
        ("casco_2.jpg", "The headset with the chin strap; on the right, the wires going to the board."),
    ]),
    ("h2", "The headset positions"),
    ("tab", [
        "Board channel",
        "Position",
        "What it is for",
    ], [
        [
            "1, 2, 3",
            "O1, O2, Pz (back of the head)",
            "The Alpha that colours the ball; in the Lantern the Alpha that must fall and the comparison Theta",
        ],
        [
            "5, 8",
            "Fz, FCz (forehead, in the middle)",
            "The forehead Theta, one of the two parts of the Lantern index",
        ],
        [
            "4",
            "Cz (centre of the head)",
            "Tense muscles; records the engagement index, which does not enter the reward",
        ],
        [
            "6, 7",
            "AF7, AF8 (above the eyes)",
            "Sentinels for blinks and eye movements",
        ],
        [
            "-",
            "C5, F5, C6, F6",
            "“Comfort” electrodes: they hold the headset and do not record",
        ],
    ], [3.6, 5.0, 8.0]),
    ("img", "04_casco.png", "The “The headset” screen: in red the back-of-head positions that colour the ball, in light grey the "
            "comfort pads."),
    ("h2", "Which electrodes are needed and why"),
    ("p", "During play all the fitted electrodes are recorded and saved, even though they do not carry the same "
          "weight. In Temari the reward comes from the back of the head; in the Lantern from the back of the "
          "head, where Alpha must fall, and from the forehead (Fz, FCz) compared with the back of the head. The "
          "other channels serve to recognise disturbances, for the reports and for any future research you may "
          "want to do on your data. Breath uses no electrode."),
    ("tab", [
        "Electrode",
        "During play",
        "If it is not fitted",
    ], [
        [
            "O1, O2, Pz (back of the head)",
            "Essential in both EEG games. In Temari their Alpha colours the ball and the Theta/Alpha ratio signals "
            "drowsiness; in the Lantern their Alpha is one of the two parts of the index, and their Theta is the "
            "term of comparison for the forehead and the brake for drowsiness.",
            "Cannot be left out.",
        ],
        [
            "Fz, FCz (forehead, in the middle)",
            "Essential in the Lantern: they give the frontal Theta, one of the two parts of the index, and their "
            "mains hum checks the contact. In Temari they count only for tense muscles.",
            "Cannot be left out.",
        ],
        [
            "Cz (centre)",
            "Recognises tense muscles; records the engagement index, which does not enter the reward.",
            "Can be left out.",
        ],
        [
            "AF7, AF8 (above the eyes)",
            "In the Lantern they act as sentinels for blinks: above the eyes a blink is much larger than on Fz and "
            "FCz, where it could slip through and spoil the Theta. They also recognise the forehead muscles.",
            "Can be left out: the games work, but in the Lantern small blinks may go unnoticed.",
        ],
        [
            "Gyroscope and accelerometer of the board",
            "They stop the reward if the head moves or the posture changes.",
            "They are inside the board: they always stay active.",
        ],
        [
            "Heart-rate strap",
            "Only in the Breath game, where the headset is not needed.",
            "Breath is done with the moon alone, without listening and without reward.",
        ],
    ], [3.6, 8.2, 4.8]),
    ("p", "Electrodes that are not fitted are marked on the “The headset” screen with one more click on the "
          "electrode type: after “dry”, “gel” and “gold cup” comes “not fitted”, drawn as a dashed circle. This "
          "is possible only for Cz, AF7 and AF8, because no game depends on them alone. A channel that is not "
          "fitted is not turned on on the board and does not enter the measures; its switch on the board must be "
          "turned towards the pins. Today's calibration is valid only with the same electrodes: if you remove "
          "one, the game asks for a new calibration."),
    ("img", "04b_casco_lanterna_af8_tolto.png", "“The headset” for the Lantern, with AF8 marked as not fitted (dashed circle). In red the positions "
            "that light the lantern."),
    ("h2", "Heart-rate strap"),
    ("p", "It is needed for the biofeedback of Breath. Without a strap Breath can be done all the same: the moon "
          "guides the breath in the same way, but without listening to the heartbeat and without reward. The game "
          "reads two types of strap."),
    ("ul", [
        "**Bluetooth**: any chest strap or sensor that sends the heartbeat with the standard Bluetooth “Heart "
        "Rate” service (Bluetooth Low Energy). The game connects by itself to the first one it finds; other "
        "apps or phones connected to the strap must be disconnected first.",
        "**ANT+**: straps that transmit in ANT+, the radio system used by many sports devices, through an ANT+ "
        "USB stick (Garmin USB-m, Garmin USB2, CooSpo, CYCPLUS, Anself and similar). With a stick that receives "
        "well, about four messages a second arrive. The true intervals between one beat and the next depend on "
        "the strap, not on the connection: straps that measure them send them over both ANT+ and Bluetooth. "
        "ANT+ support has been tested with a CooSpo stick (ANT USBStick2) and two straps, the Magene H303 and "
        "the Polar H10. The stick must be prepared once only (see below).",
    ]),
    ("tab", [
        "Strap or sensor",
        "Connection",
        "Status",
        "Notes",
    ], [
        [
            "Magene H303",
            "Bluetooth and ANT+",
            "Tested in Bluetooth and ANT+",
            "It sends beats per minute about twice a second and derives the intervals between beats from them, over "
            "both connections: the heartbeat wave comes out much smaller than it really is (see below).",
        ],
        [
            "Polar H10",
            "Bluetooth and ANT+",
            "Tested in Bluetooth and ANT+",
            "It sends the true intervals between beats, over both connections. It is the recommended strap.",
        ],
        [
            "Polar H9, H7",
            "Bluetooth (H9 also ANT+)",
            "Should work, not tested",
            "",
        ],
        [
            "Garmin HRM-Dual, HRM-Pro",
            "Bluetooth and ANT+",
            "Should work, not tested",
            "",
        ],
        [
            "Wahoo TICKR, Coospo H6 and H808S",
            "Bluetooth and ANT+",
            "Should work, not tested",
            "",
        ],
        [
            "Optical armbands (Polar Verity Sense, Coospo HW807)",
            "Bluetooth",
            "Should work, not tested",
            "They measure the heartbeat with light: somewhat less precise on the heartbeat wave.",
        ],
    ], [4.3, 3.6, 3.4, 5.3]),
    ("p", "“Should work” is an inference: these straps declare the same standard service that the game reads, but "
          "they have not been tested with Ryōkan. Watches are not on the list: even when they broadcast the "
          "heartbeat, they measure it with light at the wrist and update it slowly, and the heartbeat wave, which "
          "changes with every breath, is lost. For this game a chest strap gives better results."),
    ("p", "**Magene H303 and Polar H10 compared.** With the same person and the same guided breathing at 6 "
          "breaths per minute, the heartbeat wave measured by the game was 17-28 beats with the Polar H10 and 3-7 "
          "with the Magene. The Magene sends a heart rate per minute that is an average of several beats, and the "
          "average flattens the wave. Beat-to-beat variability (RMSSD) was 40-53 milliseconds with the H10 and 14 "
          "with the Magene, a false value because it is computed on intervals derived from the heart rate per "
          "minute: with the Magene half of the intervals equalled the previous one, with the H10 1%. With the "
          "Magene the game works, but it rewards a smaller and less precise wave. With the H10, Bluetooth and "
          "ANT+ are equivalent: in six sessions the received intervals covered the whole time, with no beats "
          "lost."),
    ("p", "**Preparing the ANT+ stick** (once only). On Windows the stick must use the WinUSB driver: download "
          "the Zadig program from [zadig.akeo.ie](https://zadig.akeo.ie/), plug in the stick, in Zadig choose "
          "*Options* → *List All Devices*, select “ANT USBStick2” (or “ANT USB-m Stick”), choose the WinUSB "
          "driver and press *Install Driver* (or *Replace Driver*, if the stick already had a driver). After this "
          "step Garmin Express no longer sees the stick; to go back, uninstall the device in Device Manager. On "
          "Linux you need permission to use the stick: add a udev rule with the command below and plug the stick "
          "in again. On macOS no preparation is needed."),
    ("nota", "echo 'SUBSYSTEM==\"usb\", ATTRS{idVendor}==\"0fcf\", ATTRS{idProduct}==\"1008\", MODE=\"0666\"' | sudo "
             "tee /etc/udev/rules.d/ant-usb.rules  (for the USB-m stick the product code is 1009)"),
    ("p", "**If the stick receives few beats.** ANT+ transmits at low power and always on the same frequency, "
          "2457 MHz, which lies inside channels 10, 11 and 12 of 2.4 GHz Wi-Fi. If the router uses one of these "
          "channels, the stick loses most messages: in a test, with Wi-Fi on channel 11, 15% arrived; on channel "
          "5, 98%. On Windows you see the channel in the properties of the Wi-Fi network; you change it in the "
          "router settings, choosing a channel between 1 and 5. Alternatively use the 5 GHz network, if the "
          "router has one, or turn Wi-Fi off while you play: the game does not need the Internet. Keeping the "
          "stick close to the strap also helps, for example with a USB extension cable. When less than one beat "
          "per second arrives, Breath says so with a notice."),
    ("h1", "3. Installation: portable versions"),
    ("p", "This is the simplest way: everything is already inside the package, Python included. Nothing is "
          "installed and the rest of the computer is not touched. Game data go to **Documents\\Ryokan\\dati** "
          "(the folder is created at the first game); another folder can be chosen in Settings."),
    ("h2", "Windows"),
    ("ol", [
        "Copy **Ryokan-1.3.0-windows.zip** wherever you like, for example to Documents.",
        "Right-click the file → **Extract All…** → Extract. The folder Ryokan-1.3.0-windows appears (a few "
        "thousand files: it takes a few minutes). Do not start the game by opening the zip with a double-click "
        "and clicking inside it: Windows would run it from a temporary folder without the other parts.",
        "Open the folder and double-click **Ryokan.bat**. The first time, Windows may show the warning “Windows "
        "protected your PC”: click *More info* → *Run anyway*.",
        "If the window does not appear, start **Ryokan (con messaggi).bat**: a black window shows the error. "
        "Errors are also written to %APPDATA%\\Ryokan\\errori.log.",
    ]),
    ("h2", "Linux (x86_64)"),
    ("ol", [
        "Copy **Ryokan-1.3.0-linux-x86_64.run** to your home folder.",
        "In a terminal: *sh Ryokan-1.3.0-linux-x86_64.run*. The package extracts itself to ~/Ryokan-1.3.0 and "
        "starts the game. With *--cartella FOLDER* you choose another folder, with *--solo-estrai* you extract "
        "it without starting it.",
        "After that, start it with **~/Ryokan-1.3.0/Ryokan.sh**.",
        "To read the board you need permission on the serial port: usually it is enough to add yourself to the "
        "dialout group (*sudo usermod -aG dialout $USER*, then log out and back in). The board's port is "
        "usually called /dev/ttyUSB0.",
    ]),
    ("h2", "macOS"),
    ("ol", [
        "Choose the zip for your processor: **Ryokan-1.3.0-macos-arm64.zip** for Macs with an Apple chip (M1 "
        "and later), **Ryokan-1.3.0-macos-x86_64.zip** for Macs with an Intel processor. Unpack it with a "
        "double-click.",
        "Ryōkan is not signed by a developer registered with Apple, so macOS blocks it the first time. "
        "Right-click **Ryokan.app** → *Open*, then *Open* again. On macOS 15 and later: try to open it, close "
        "the warning, then in *System Settings* → *Privacy & Security* press *Open Anyway*.",
        "If macOS says that the application is damaged, open Terminal and type *xattr -dr com.apple.quarantine* "
        "followed by the path of the folder (you can drag the folder into the Terminal window). The command "
        "removes the “downloaded from the Internet” mark.",
        "The first time the strap connects, macOS asks for permission to use Bluetooth: grant it. If the "
        "application does not start, **Ryokan.command** opens Terminal and shows the messages. The instructions "
        "are also in the file LEGGIMI-macOS.txt.",
    ]),
    ("h2", "What is in the folder"),
    ("tab", [
        "In the folder",
        "What it is",
    ], [
        [
            "Ryokan.bat, Ryokan.sh, Ryokan.app",
            "Starts the game (Windows, Linux, macOS)",
        ],
        [
            "Ryokan (con messaggi).bat, Ryokan.command",
            "Starts the game showing any errors",
        ],
        [
            "python",
            "Standalone Python 3.13 with the libraries (BrainFlow, pygame-ce, NumPy, Matplotlib, Bleak, pySerial, "
            "openant, pyusb)",
        ],
        [
            "ryokan",
            "The game: code, texts in the four languages, images, sounds, fonts",
        ],
        [
            "Guida_Ryokan_IT.pdf and translations",
            "This guide in Italian, English, French and Spanish",
        ],
        [
            "LEGGIMI.md, README.md, LISEZMOI.md, LEAME.md",
            "Short instructions in the four languages",
        ],
        [
            "LICENSE.txt, LICENSE-CC-BY-NC-SA-4.0.txt, CREDITS_EN.md",
            "Licences and credits for images, sounds, fonts, libraries",
        ],
    ], [6.4, 10.2]),
    ("p", "To update to a new version, just unpack it and start it. Settings are kept in %APPDATA%\\Ryokan on "
          "Windows and in ~/.config/ryokan on Linux and macOS, game data in Documents\\Ryokan\\dati: the new version "
          "finds them, and the first time it also picks up the settings of an earlier version that kept them next to "
          "the program. New options start from the recommended value, and the choices you changed stay."),
    ("h1", "4. Installation: command-line version"),
    ("p", "For those who already use Python. You need Python 3.10 or later."),
    ("ol", [
        "Copy the Ryokan folder (the one with pyproject.toml) wherever you want.",
        "Open a terminal (on Windows the Command Prompt or PowerShell) and go into the folder, for example *cd "
        "Documents/Ryokan*.",
        "Install with *python -m pip install .*: it installs only the libraries that are missing.",
        "Start with *ryokan* or *python -m ryokan*.",
    ]),
    ("p", "You can also play without installing: from the Ryokan folder *python -m ryokan* is enough, if the "
          "libraries are already there. *python -m ryokan --versione* shows the version. As in the portable "
          "versions, settings are in %APPDATA%\\Ryokan on Windows and in ~/.config/ryokan on Linux and macOS; the "
          "environment variable RYOKAN_CONFIG lets you point to another folder."),
    ("h1", "5. First start"),
    ("h2", "Language"),
    ("p", "At the top right of the start screen: IT, EN, FR, ES (Italian, English, French, Spanish). At the first "
          "start the game is in English; the chosen language stays saved."),
    ("h2", "Window, full screen and resolution"),
    ("p", "The game opens in a window that fills almost the whole screen; the window can be enlarged or shrunk "
          "with the mouse. F11, or the “Full screen” item in Settings, switches to full screen and back at any "
          "moment: a measurement in progress continues."),
    ("p", "The reference layout is that of a 1366×768 laptop. On other screens everything is enlarged or reduced "
          "in proportion, without cutting anything, from 800×600 to 4K. On small screens the text comes out "
          "smaller; on large ones, enlarged, it is a little less sharp than at its true size."),
    ("h2", "Settings"),
    ("img", "02_impostazioni.png", "The settings, with developer mode turned on."),
    ("tab", [
        "Item",
        "What it does",
        "Initial value",
    ], [
        [
            "Language",
            "Italian, English, French, Spanish.",
            "English",
        ],
        [
            "Board port",
            "The serial port of the Knight Board. The ports found appear beside it: a click selects one.",
            "COM5 (Windows), /dev/ttyUSB0",
        ],
        [
            "Data folder",
            "Where games, calibrations and progress go.",
            "Documents\\Ryokan\\dati",
        ],
        [
            "Rounds per game, Minutes per round",
            "Length of the game. They can also be changed on the screen before the game.",
            "3 of 2 minutes",
        ],
        [
            "Initial rest",
            "Seconds of rest with eyes open at the start: they are used to choose the threshold.",
            "60 s",
        ],
        [
            "Breath (duration)",
            "Minutes of guided breathing. It can also be changed on the Breath screen.",
            "10",
        ],
        [
            "Mental task",
            "The task suggested in the Lantern: words that start with a letter, things in a category (animals, "
            "cities, jobs…) or counting backwards by 3. At each round, and every minute within the round, the game "
            "offers a new letter, category or starting number.",
            "words",
        ],
        [
            "Level",
            "Easy, Normal or Hard: how much better than your rest you must do to get the reward (chapter 6, “How "
            "the game decides the reward”).",
            "Normal",
        ],
        [
            "Mains 50 Hz / 60 Hz",
            "The frequency of the electric current in your country: 50 Hz in Europe, Africa and most of Asia, 60 Hz "
            "in North America, in part of South America and in Japan. The contact check and the game measure the "
            "hum at this frequency; if the contact check sees the hum of the other one, it says so.",
            "50 Hz",
        ],
        [
            "Music in menus",
            "Slow music (guzheng zither and xiao flute, composed and synthesized by the program) on the screens "
            "before play. It turns off by itself during the contact check, the calibration and the games.",
            "yes",
        ],
        [
            "Volume, ambient sounds, breath sounds",
            "The ambience is quiet (bells or pond depending on the season; none in winter, because in the games the "
            "wind is a signal) so as not to disturb the measurement.",
            "7, yes, yes",
        ],
        [
            "Developer mode",
            "Shows the replay of recordings, the task test and the honesty test (chapter 11).",
            "no",
        ],
        [
            "Full screen",
            "Full-screen play.",
            "no",
        ],
    ], [4.0, 9.6, 3.0]),
    ("h2", "Who is playing"),
    ("p", "Each person has their own data, calibrations and progress (embroidered balls, bells, minutes of "
          "breathing, best breath). Choose a name from the list or type a new one and press Create."),
    ("h1", "6. The course of a game"),
    ("p", "After Play you choose the game and where the signal comes from: with the NeuroPawn headset, or “Try "
          "without headset” (simulated signal, chapter 11). For Breath you choose between “With the headset”, "
          "which also records the EEG, but only to look at it later, and “Without headset (strap only)”. From the "
          "headset to the calibration, the four steps of the preparation (Headset, Connection, Contact, "
          "Calibration) are marked at the top right, with the current one highlighted."),
    ("img", "03_modalita.png", "The choice of game and of signal source."),
    ("h2", "1 · The headset"),
    ("p", "The diagram of the head shows the positions. For each one you indicate the electrode type (dry, gel, "
          "gold cup, and for Cz, AF7 and AF8 also “not fitted”: a click changes it) and which side the ear clip "
          "is on. The choices stay saved. If you change electrode type compared with last time, the game advises "
          "the complete calibration."),
    ("h2", "2 · Connection"),
    ("p", "The game opens the port, makes up to three attempts and turns on the channels one at a time. It takes "
          "about 20 seconds."),
    ("h2", "3 · Contact check"),
    ("p", "Before starting it is worth checking that every wire is in its correct input on the board and pushed "
          "all the way in: a wire in the wrong input or inserted halfway gives hum on many electrodes at once."),
    ("p", "Ten seconds still with your eyes open. Then the first beep sounds, together with the words “Clench "
          "your teeth now” and a countdown: clench your teeth at once and keep them clenched until the second "
          "beep, three seconds later. At the end a map of the head marks each electrode: a green circle with ✓ if "
          "it is fine, a red ring with ✗ if it needs fixing. Beside it, for each electrode to fix, the game says "
          "what is wrong and what to do. The “Details” button shows the numbers."),
    ("img", "05_contatto.png", "The contact check: in green the electrodes that are fine, in red those to fix, with what to do."),
    ("p", "During the ten seconds of stillness the screen shows only a dot and a ring that slowly closes, so that "
          "there is nothing to read. In the result only the electrodes the chosen game needs count: for Temari "
          "O1, O2 and Pz, for Lantern also Fz and FCz. Any other electrode to fix is marked by a golden ring, "
          "with a note that this game does not need it, and does not stop you playing."),
    ("tab", [
        "Check",
        "Good if",
        "If it fails",
    ], [
        [
            "Signal (amplitude at rest)",
            "below 60 µV (150 µV for AF7 and AF8, which see the blinks)",
            "“too restless”: contact that moves or is poor",
        ],
        [
            "Mains hum (50 or 60 Hz)",
            "below 35 µV",
            "“electrical hum”: weak contact, cable near a socket. If it is high on almost all electrodes at once "
            "the cause is shared: computer plugged into the mains, clip barely touching the lobe, wires not fully "
            "inserted",
        ],
        [
            "Reaction to clenched teeth",
            "the muscle signal grows at least 3 times (1.5 times for O1 and O2, far from the jaw)",
            "“does not feel the teeth”: the electrode does not touch the skin",
        ],
        [
            "Saturation",
            "never at the limit of the board",
            "“saturated”: the electrode does not touch",
        ],
        [
            "All channels identical",
            "the channels differ from one another",
            "ear clip or reference detached",
        ],
    ], [4.2, 5.6, 6.8]),
    ("p", "You can repeat the check or continue anyway: disturbed stretches are not rewarded. Each check saves "
          "the raw signal and the results in the data folder, in “ryokan-contatto”, so that a doubtful check can "
          "be looked at again later."),
    ("h2", "4 · Today's calibration"),
    ("p", "A few gestures guided by the beeps. The game measures how much each gesture raises the signal compared "
          "with rest and uses half of the response as the disturbance threshold, within safe limits."),
    ("tab", [
        "Version",
        "Gestures",
        "When to choose it",
    ], [
        [
            "Short (about 1 minute)",
            "rest, blinks, swallowing (and clenched teeth if the contact check did not measure them)",
            "usually: the other thresholds come from the last complete one",
        ],
        [
            "Complete (about 3 minutes)",
            "rest, blinks, teeth, forehead, swallowing, head turned, head forward, final rest",
            "the first time, if the last complete one is more than 14 days old, if the electrodes have changed",
        ],
        [
            "Reuse today's",
            "none",
            "if today you have already done a calibration with the same electrodes and have not taken off the "
            "headset",
        ],
    ], [4.0, 7.0, 5.6]),
    ("p", "The calibration checks itself, without any need to read numbers. Each step is judged as soon as it "
          "ends:"),
    ("ul", [
        "**stillness** is good if at most a quarter of the seconds have disturbances from muscles, from a "
        "moving head or from slow waves on the electrodes far from the eyes (spontaneous blinks do not count: "
        "with eyes open they are normal);",
        "**a gesture** is “clearly visible” if it raises the signal enough to calibrate its threshold and at "
        "least half of the repetitions are recognised; “barely visible” if only a few are recognised; “almost "
        "invisible” if none are.",
    ]),
    ("p", "If a step fails, the screen says why and how to do it better (for example “blink right at the beep, "
          "closing your eyes well”), and you choose between repeating it (R key) and going on (SPACE). Each step "
          "can be attempted at most three times. Discarded attempts stay in the raw file, marked by marker 98, "
          "but do not enter the calculation. If a gesture is not visible, for that disturbance the game uses the "
          "starting values, which are fine almost always; if the stillness stays restless, no threshold is "
          "calibrated, because with a restless reference the thresholds would come out too sensitive."),
    ("img", "06_taratura_esito.png", "A step to redo: what is wrong, how to redo it, and the choice between repeating and going on."),
    ("p", "At the end a summary with ✓ (good), ! (worth noting) and ✗ (failed) says whether you can play, what "
          "the game will do with each disturbance and which electrodes to check. The gestures recognised well "
          "share a single line. A gesture can also be clearly visible but much weaker, or stronger, than in "
          "previous calibrations: its line says so with a “!”. The calibration is valid all the same; a gesture "
          "weaker than usual often means that an electrode is touching less well than usual, and it is worth "
          "checking it. If it is worth redoing the calibration, the “Redo the calibration” button appears."),
    ("img", "07_taratura_riassunto.png", "The calibration summary: here swallowing was not visible and the game uses the starting values for "
            "that disturbance."),
    ("h2", "5 · The game"),
    ("ul", [
        "**Rest** (60 seconds): eyes open, soft gaze on the landscape. The first 30 seconds serve to learn your "
        "calm signal, the rest to choose the threshold. If there are too many disturbances the rest is extended "
        "by 30 seconds.",
        "**In the Lantern only, a 30-second task trial.** First a box shows the task; when you press SPACE the "
        "box disappears and only the scene remains, because reading during the measurement would make the eyes "
        "move. At the end the game says whether your concentration index rose clearly (at least 0.3 standard "
        "deviations above rest), a little, or whether disturbances made it impossible to tell, and uses the "
        "answer to update the weights of the index (chapter 8).",
        "**Round**: the game responds to the mind. At the top only “Round 1/3” remains, so the gaze has nothing "
        "to read. In the Lantern the task item (the letter, the category or the starting number) is written, "
        "faintly, on the paper of the lantern; every minute it changes, with a soft sound, and for a few "
        "seconds it shows more strongly. The number and length of the rounds are chosen on the screen before "
        "the game, with the buttons at the bottom; 3 rounds of 2 minutes are recommended.",
        "**Pause** between rounds: first the game shows you again what the round gained, the stitches "
        "embroidered one at a time on the big ball (Temari) or the bells lighting up again one after the other "
        "(Lantern), each with its note; SPACE skips. Then breathe, stretch, and SPACE continues. The pause says "
        "how much the Alpha (Temari) or the concentration index (Lantern) rose compared with rest, how much "
        "time was lost to disturbances and to which disturbance above all.",
        "**End**: a poem by Ryōkan and a Hiroshige print of the season, the results, a “What this means” box "
        "and the report.",
    ]),
    ("img", "12_temari_pausa.png", "The pause between Temari rounds: the stitches embroidered in the round reappear one at a time on the "
            "big ball, each with its note."),
    ("p", "Esc stops the game and asks what to do: S saves what there is, X discards it, any other key continues. "
          "While the question is open the round time does not run. After X, for 6 seconds a notice lets you "
          "change your mind: Z saves the game anyway. **Signal interrupted.** If the board sends no data for 4 "
          "seconds (cable unplugged, flat battery, connection lost), the game pauses by itself and says what to "
          "check; R reconnects the board, and when the data come back the round resumes where it was. The time "
          "without signal does not count, and the game file records the interruptions."),
    ("h2", "How the game decides the reward"),
    ("p", "The threshold, that is the level the measure must exceed to get the reward, starts from your rest. The "
          "game keeps all the rest values and puts them in order: at the Normal level, in the first round the "
          "threshold is higher than 55% of the moments of rest, in the second higher than 62%, in the third and "
          "later ones higher than 70%. So the reward comes only when you do better than your rest, and a little "
          "better in each round."),
    ("tab", [
        "Level",
        "Round 1",
        "Round 2",
        "Round 3 and later",
    ], [
        [
            "Easy",
            "50%",
            "55%",
            "60%",
        ],
        [
            "Normal",
            "55%",
            "62%",
            "70%",
        ],
        [
            "Hard",
            "62%",
            "70%",
            "80%",
        ],
    ], [2.6, 2.2, 2.2, 3.2]),
    ("p", "During a round the threshold can only rise: every 10 seconds the game looks at the last 30 and, if the "
          "reward came much more often than the target (about half the time in Temari, two thirds in the "
          "Lantern), it raises the threshold a little. It never drops below the starting level of the round, and if "
          "at the end of a round it is higher than the level of the next one, the next round starts from there. "
          "The moments in which a sign of drowsiness stops the reward do not count in this calculation. If the "
          "reward comes almost always or almost never, at the end the game suggests changing level."),
    ("p", "The thresholds are design choices, not values taken from a study: they serve to make the reward signal "
          "a change compared with that day's rest, and not a state that was already there."),
    ("p", "The reward does not follow each single instant: the game looks at the average of the last 3 seconds of "
          "clean signal, because from one instant to the next the EEG changes almost at random. This is why the "
          "ball and the lantern respond a few seconds late: when you try something, wait 3-5 seconds before "
          "judging its effect. The ball fills with colour and turns grey, and the light grows and fades, at the "
          "same speed: they stay lit only as long as the signal stays above the threshold."),
    ("p", "Before and after the game, the game asks for a number from 0 to 10: in Temari how much calm you feel, "
          "in Lantern how easy it feels to concentrate. You can skip it. At the end the two numbers appear in the "
          "results and stay in the data, so over time you can see whether the games with more reward are also the "
          "ones in which you feel better."),
    ("h1", "7. The three games"),
    ("h2", "Temari (stillness)"),
    ("p", "A temari is a hand-embroidered ball, a traditional Japanese toy: thread is wound around a soft core "
          "and coloured patterns are embroidered on top. In front of the hut, Ryōkan's ball stays still on the "
          "meadow, its centre at the height of the horizon, where the gaze rests straight ahead, and fills with "
          "colour when the Alpha at the back of the head (average of O1, O2, Pz) exceeds the threshold; when the "
          "reward stops it turns grey again. It never moves and its colour changes slowly and evenly, because "
          "following an object with the eyes and lively visual effects lower precisely the Alpha at the back of "
          "the head and disturb the electrodes. The landscape mirrors the mind, with slow, small movements: when "
          "Alpha is far from the threshold more snow falls (petals or leaves, depending on the season) and the "
          "tree sways a little; when the mind settles the snow thins out and the tree stands still. The main "
          "signal is the sound: the wind blows hard with a restless mind and falls silent with a quiet one, and "
          "while the ball is in colour a singing bowl sounds, so the game can be followed without looking. The "
          "wind follows the higher of the ball's colour and the closeness of the measure to the threshold, with a "
          "few seconds' delay; during the initial rest and the pauses it stays halfway, always the same, so as "
          "not to change the reference measure."),
    ("p", "If the Theta at the back of the head grows relative to Alpha more than it did at rest, the reward "
          "stops: a rising Theta/Alpha ratio is a sign of drowsiness or of a wandering mind (Braboszcz & Delorme, "
          "2011). The ratio, and not Theta alone, tells stillness from drowsiness, because in meditation Alpha and "
          "Theta often grow together (Lomas et al., 2015). Play with your eyes open: closing them raises Alpha a "
          "lot and would give the reward without any change in the mind (chapter 8)."),
    ("p", "Every 20 seconds in colour, added up across games, add a stitch to the embroidered chrysanthemum. With "
          "48 stitches the ball is finished, goes into the collection, and a new one in other colours begins. "
          "During the round evening slowly falls over the landscape."),
    ("img", "11_temari_ripresa.png", "Temari: the ball in colour in front of the hut; at the top only the round number."),
    ("p", "The bands are personal: in the first 30 seconds of rest the game looks for your Alpha peak (the "
          "frequency at which your Alpha is strongest, usually between 8 and 12 oscillations per second) and "
          "shifts Alpha and Theta around that peak. If the peak cannot be seen clearly, the 8-12 and 4-7 Hz bands "
          "remain. The report says which peak was found."),
    ("p", "At the end the “What this means” box explains how much your Alpha rose compared with rest in each "
          "round (as a percentage), whether it grew from one round to the next, how much time was lost to "
          "disturbances and how it went compared with the previous game."),
    ("img", "13_temari_fine.png", "The end of Temari: the balls of the collection, the poem and the “What this means” box."),
    ("p", "**How to help the ball:** do not push it. Soft gaze, loose jaw and shoulders, slow breathing; if a "
          "thought comes, let it pass."),
    ("h2", "Lantern (concentration)"),
    ("p", "It is evening. In the middle of the screen there is a paper lantern that never moves, so the eyes can "
          "stay still or half-closed. As long as concentration holds, the flame rises and the halo widens; when "
          "it drops, the light draws in, within a few seconds. Each second of good light warms the colour of the "
          "paper and widens the pool of light on the ground, which does not shrink back. Every 15 seconds of good "
          "light a bell rings, each time a higher note of the pentatonic scale, and one of the five bells hanging "
          "under the lantern lights up. The bells let you follow the game even with your eyes half-closed."),
    ("p", "Concentrating, here, means keeping a silent mental task going. The game suggests one (words with a "
          "letter, things in a category, numbers backwards), but a task of your own is fine too. The game "
          "measures it with a concentration index made of two signals, the back-of-head Alpha and the forehead "
          "Theta, compared with your rest without a task, plus a brake for drowsiness. At first the two parts "
          "weigh the same. At every task trial, and with the task test, the game looks at which of the two "
          "responds more in you, Alpha falling or Theta rising, and gives it a little more weight, because the "
          "measures that best follow attention differ from person to person (Fahimi et al., 2017). The trials add "
          "up from game to game, so the weights move slowly, and neither part drops below a fifth. A trial with "
          "signs of drowsiness does not count. The weights used are written in the final box."),
    ("p", "**The back-of-head Alpha** (O1, O2, Pz) usually falls when the mind works on words and meanings, and "
          "rises with calm and relaxation; with some inward-turned tasks, such as mental arithmetic, it can rise "
          "instead, and this is why the game suggests words or categories. **The forehead Theta** (Fz, FCz) grows "
          "with mental effort and with working memory, but not clearly in everyone. **The back-of-head Theta** "
          "rises with drowsiness and with wandering thoughts: the game counts only the Theta that rises more at "
          "the front than at the back, and if the back-of-head Theta exceeds your rest by one standard deviation "
          "the lantern sinks almost to an ember. The engagement index and the blinks go into the data but do not "
          "decide the reward. The reasons for these choices, with the studies they rest on, are in chapter 8."),
    ("p", "Fz is the electrode with the most fragile contact, and a worsening contact raises the slow waves and "
          "could light the lantern for technical reasons. This is why the game checks the mains hum on Fz and "
          "FCz: if it rises more than 4 times over rest, the reward is suspended."),
    ("p", "Blinks and eye movements disturb precisely Fz and FCz: in those moments the lantern gets no reward. To "
          "recognise them the game also looks at AF7 and AF8, above the eyes, where a blink is much larger. Those "
          "who blink often will see the lantern paused for part of the time; the threshold adapts only on clean "
          "stretches, so the pauses do not make the game easier or harder."),
    ("img", "11_lanterna_ripresa.png", "Lantern: the high flame, the task item written on the paper, the pool of light and the bells under the "
            "lantern."),
    ("p", "At the end the “What this means” box explains how much the Lantern index rose compared with rest, what "
          "the back-of-head Alpha did, for how long there was drowsiness and how the task trial went."),
    ("img", "13_lanterna_fine.png", "The end of the Lantern, with the “What this means” box."),
    ("p", "**How to keep the lantern lit:** stay on the task even when the words do not come: searching calmly "
          "counts as much as finding. Muscle effort does not help: if you clench your teeth or forehead a gust of "
          "wind rises, the flame flickers and the reward stops. Concentrating is not clenching."),
    ("h2", "Breath"),
    ("p", "Breath is a heart-rate biofeedback and helps you calm down with the breath, for example when anxiety "
          "speeds up the heart. You breathe following the moon: it opens as you breathe in and closes as you "
          "breathe out. You can also do it with your eyes closed: the sound follows the moon, whatever the length "
          "of the phases: a bright chord that swells as the moon opens and a lower one that fades as it closes, "
          "so you hear when to switch and how long each phase lasts. The two sounds are turned off with the "
          "“Breath sound” item in Settings. The length is chosen on the Breath screen: 10 minutes are "
          "recommended."),
    ("p", "**The heartbeat wave.** The heart does not beat like a metronome. When you breathe in it speeds up a "
          "little, when you breathe out it slows down: for example it goes from 60 to 70 beats per minute and "
          "back to 60, with every breath. The difference, here 10, is the heartbeat wave (in medicine it is "
          "called respiratory sinus arrhythmia, and it is normal and healthy). It is made mainly by the vagus "
          "nerve, a kind of brake on the heart that loosens as you breathe in and tightens as you breathe out; its "
          "size, however, also depends on how slow and deep the breath is (chapter 8). Breathing slowly, around 6 breaths per minute, breath, heartbeat and blood-pressure "
          "reflexes move together and the wave becomes as wide as it can be: this is called resonance (Lehrer & "
          "Gevirtz, 2014). The heartbeat follows the breath with a small delay, more noticeable at slow paces: "
          "the red curve and the moon do not quite coincide, and that is normal."),
    ("p", "With the strap the game starts with two minutes of **listening** while you breathe freely: the moon "
          "stands still and you breathe as it comes. Then the moon guides the breath and at every breath the game "
          "measures the wave, that is the difference between the highest and the lowest heart rate of that "
          "breath. The reward comes for each breath in which the wave is at least as wide as your **usual wave** "
          "and follows the breath steadily: the heartbeat rises and falls together with the moon, not in jolts. "
          "The usual wave is the median of your last five sessions; on days when the wave is smaller than usual, "
          "the reward goes to the best breaths of the session, those above the median of the last twelve, and the "
          "game says so at the end; the first time the game measures it on the first six breaths after the moon "
          "has finished slowing down, and gives no rewards until then. With the reward the moon is surrounded by "
          "a golden halo. Inside the moon a line tells you at every breath how it is going: the wave of the "
          "breath just finished, how much was needed, and a tip if it was not enough (breathe out slowly and "
          "fully, follow the moon)."),
    ("p", "**The panel.** At the bottom left, the bars of the wave of the last breaths, with the number of the "
          "last one; at the top right the wave that gives the reward and the heart rate; below, the red "
          "heart-rate curve over the dashed curve of the guided breath. If too few beats arrive from the strap, a "
          "notice at the top left says that the wave cannot be measured well and what to do. With a strap that "
          "sends the true intervals between beats, such as the Polar H10, the game computes the heart rate from "
          "each of them; otherwise it uses the strap's heart rate per minute, averaged over several beats, which "
          "flattens the wave."),
    ("p", "**The landscape and recovery.** The landscape follows your heartbeat, like a mirror. When the average "
          "heart rate of the last breath is above your resting rate the wind rises and the pond under the moon "
          "ripples; when it comes down, the wind drops and the pond grows smooth again. When your heart rate "
          "reaches a new low, or comes back down after a rise, a firefly lights up, with a soft note. If your "
          "heart rate starts high, at least 5 above your resting rate, and then comes back to it, the bell rings "
          "and a star appears: this is recovery, and at the end the game says how long it took. The game works out your resting rate by itself: it is the middle value (the median) of the listening phases of the last ten sessions in which you marked little agitation (0 to 3). It needs at least three; before that it uses the lowest minute of the last five sessions, and before that the listening phase of the session itself. The value updates by itself: if your calm listening phases change, the line follows them after a few sessions, while a single unusual day does not move it. Green fireflies are compared with that day's listening phase instead, so even on an agitated day you can see when your heart rate comes back down. Before and after the session the game asks how agitated you feel, from 0 to 10: this "
          "is the result that matters most, because within a session agitation changes more than heart rate. With "
          "“Free: find your own way” the moon stays still and nobody guides your breathing: there is only the "
          "landscape, and you discover what calms you. At the end a chart shows the heart rate of the session, "
          "the line of your resting rate, the fireflies and the star, if there was one."),
    ("p", "**With the headset.** If you also wear the headset in Breath, the day's calibration comes before the session and the EEG is only recorded while you play. The full report then shows, under the heartbeat, the back-of-head and forehead waves (Delta, Theta, Alpha, Beta) every 30 seconds compared with the listening phase, with disturbed moments in grey, and a few measures: back-of-head Alpha and its frequency, forehead Theta, the Theta/Alpha ratio as a sign of drowsiness and, when the moon guides, the difference in Alpha between breathing out and breathing in. Studies on slow breathing do not agree (in some Alpha rises, in others it falls): the report only compares the session with its own listening phase and gives no verdict."),
    ("p", "**How to read the landscape.** The reference is your resting heart rate, or the listening phase until "
          "your rest is known. The wind is barely audible when your heart rate is at your reference or below, and "
          "grows a little for each extra beat per minute, up to the maximum at 12 beats above; the pond does the "
          "opposite. You can also see the wind in the reeds on the bank, which bend and sway. The landscape uses "
          "the average heart rate of the last breath, that is of the last 10 seconds, because the heartbeat rises "
          "with every in-breath and falls with every out-breath: when you try something (loosening your "
          "shoulders, breathing out longer, letting a thought go) wait 10-20 seconds before looking at its "
          "effect. The red curve in the bottom panel shows the heartbeat moment by moment instead. Fireflies come "
          "in two colours. A yellow firefly lights up when your heart rate drops below the lowest value of the "
          "last 3 minutes, so they can also come late in the session. A green firefly, with a slightly lower "
          "note, lights up when your heart rate, after a rise, comes back down by at least 7 beats and is at "
          "least 3 below the heart rate of that session's listening phase; at most one comes per minute. When "
          "your heart rate stays at rest, that is on the dashed line of the final graph or at most one beat above "
          "it, every 20 seconds in a row a small star lights up in the sky, with the sound of a distant bell; "
          "dips above it shorter than 5 seconds do not break the count, and the stars stay lit until the end. "
          "Breathe comfortably: if you hold your breath the heart rate drops for a few seconds and rises again "
          "when you breathe, and what counts is where it stays overall. Fireflies start after the first 45 "
          "seconds and are at least 12 seconds apart. A very deep breath raises the heart rate while you breathe "
          "in: the wind may grow for a few seconds even while you are calming down."),
    ("p", "**The search for the breath.** The moon starts a little faster than everyday breathing (the first time "
          "at 9 breaths per minute) and slows down gently. Then it looks for the breath that gives you the widest "
          "wave: it tries breaths close to the best one known, changing the pace (between 4.5 and 7.5 breaths per "
          "minute, half a breath at a time) or the ratio between in-breath and out-breath (from equal up to an "
          "out-breath twice as long)."),
    ("p", "Each trial lasts about 40 seconds and is placed between two stretches of the reference breath, the "
          "best one known. The wave of each stretch is measured over its last 30 seconds, because the heart takes "
          "a few breaths to adapt. The gain of a trial is its wave minus the average of the two references beside "
          "it. A trial wins if it widens the wave by at least 4 beats, and becomes the new reference only if it "
          "wins a second time, in the same session or a later one, with an average gain of at least 2 beats. The "
          "wave of the same breath varies a lot from one stretch to the next, and a slower breath gives the "
          "heartbeat more time to rise and fall: with a single win the search would chase chance and drift "
          "towards the slowest breath. If during a trial the average heart rate rises 4 beats above the "
          "reference, the trial stops: that breath was tiring. Trials happen only in the first minutes of the "
          "session, at most 4 and no more than half; then the moon keeps the best breath until the end, so the "
          "heart rate has time to settle, and the line inside the moon says so. When the best breath stays the "
          "same for two sessions in a row, the moon makes at most one trial per session. The game remembers the "
          "best breath, the trials made and those still to confirm, and next time starts from there."),
    ("p", "**Why a personal search, and why the reward follows the wave.** Each person has their own resonance "
          "pace, in adults usually between 4.5 and 6.5 breaths per minute (Shaffer & Meehan, 2020); the way of "
          "looking for it, with alternating references and trials, is a choice of this game. The wave responds to "
          "every breath, so the reward comes at once when the breathing works; the average heart rate, on the "
          "other hand, changes little within a session (Shao et al., 2024), and this is why the game does not use "
          "it as the reward. The reasons, with the studies, are in chapter 8."),
    ("img", "21_respiro_onda.png", "Breath: inside the moon the comment on the breath just finished, the golden halo of the reward, the "
            "heartbeat (red) and the bars of the wave for each breath."),
    ("p", "At the end the numbers say for how many minutes you breathed with the moon, the heart rate during "
          "listening and in the last minute, by how many beats the heart rate rose and fell on average at each "
          "breath (next to it, how much usually) and how many fireflies lit up, your agitation before and after "
          "and, if there was one, the recovery time; on the right a chart shows the heart rate of the session. "
          "The “What this means” box explains them: whether the heart rate dropped, how it changed in the "
          "previous sessions, whether the wave was wider or narrower than usual, how many breaths were rewarded, "
          "which breaths were tried and which is the best so far. If too few beats arrived from the strap, the "
          "box starts by saying so."),
    ("img", "22_respiro_fine.png", "The end of Breath with the “What this means” box."),
    ("nota", "Breathe through the nose without forcing. If you feel dizzy, go back to breathing freely. Breath does "
             "not replace medication or heart treatment: if the heartbeat is very fast for no reason, with chest "
             "pain, shortness of breath or fainting, see a doctor."),
    ("h1", "8. The scientific basis of the games"),
    ("p", "This chapter explains, game by game, what Ryōkan measures, why it chose that measure, what the studies "
          "say about it and which parts are instead choices made for this game. The paragraphs that begin with "
          "“What the studies say” report published results, with the author and the year; those that begin with "
          "“Design choices” describe rules and numbers decided for the game, which no study has put to the test. "
          "The full references are at the end of the guide, in “Examples of reference literature”."),
    ("h2", "What the game measures and what it cannot tell"),
    ("p", "Ryōkan records two signals: the electrical activity of the brain picked up by the electrodes of the "
          "headset (EEG) and the heartbeat sent by the strap. From these signals it computes a few numbers and "
          "compares them, moment by moment, with those of the rest at the start of the same game. The reward says "
          "only that a number has moved in the desired direction compared with that rest. It does not say that "
          "you are meditating, that you are concentrated in an absolute sense or that your brain and heart are "
          "healthy. Ryōkan is not a medical device: it does not diagnose or treat, and its numbers cannot be "
          "compared with those of a clinical EEG or electrocardiogram, nor with those of another person."),
    ("p", "Neurofeedback rests on learning by reinforcement: if a state of the brain is rewarded at once, over "
          "time it becomes easier to find again (Sitaram et al., 2017). Whether this learning brings benefits "
          "outside the session is instead debated. In many studies those who receive a fake reward, which does not "
          "follow their own brain, improve almost as much as those who receive the real one, and part of the "
          "effect seems to come from expectations, motivation and the very fact of stopping in silence (Thibault "
          "& Raz, 2017). This is why a large group of researchers asks that studies compare the real reward with a "
          "fake one and describe precisely what they measured (Ros et al., 2020). Ryōkan has not been tested in a "
          "study of this kind; the honesty test in developer mode (chapter 11) does, however, let each person run "
          "a small check of the same sort on their own games."),
    ("h2", "The EEG signal and how the game cleans it"),
    ("p", "The EEG is made of overlapping oscillations. They are described by their frequency, that is how many "
          "times they oscillate in a second (hertz, Hz), and grouped into bands: Theta between 4 and 8 Hz, Alpha "
          "between 8 and 12 Hz, Beta above 13 Hz. The power of a band says how strong that oscillation is in a "
          "stretch of signal. Every quarter of a second the game computes the power of the bands over the last "
          "second of signal and expresses it on a logarithmic scale, so that a doubling counts the same whether "
          "the wave is weak or strong."),
    ("p", "**Personal bands.** The frequency at which Alpha is strongest, the Alpha peak, changes from person to "
          "person, usually between 8 and 12 Hz, and it also changes with age. For this reason Klimesch (1999) "
          "proposes not to use fixed bands but to build them around each person's peak. In the first 30 seconds of "
          "rest the game looks for the peak on O1, O2 and Pz after removing the background trend of the spectrum, "
          "that is the steady fall of EEG power as frequency rises, as Donoghue et al. (2020) propose, and accepts "
          "it only if it stands out clearly. From there Alpha runs from 2 Hz below the peak to 2 Hz above it, the "
          "back-of-head Theta from 6 to 3 Hz below the peak (not below 3.5 Hz) and the forehead Theta from 4 Hz to "
          "2 Hz below the peak (at most 8 Hz). Without a clear peak the 8-12, 4-7 and 4-8 Hz bands remain. The "
          "principle comes from the literature; the exact limits of the bands are an adaptation chosen for the "
          "game."),
    ("p", "**The comparison with rest.** Two statistical tools come up often. The standard deviation measures how "
          "far the rest values usually lie from their average; the z score says how many standard deviations a "
          "value lies above or below the average of the rest, and lets different measures be added on the same "
          "scale. A quantile is the value below which a given share of the moments of rest falls: the 0.70 "
          "quantile is higher than 70% of those moments. The reference is always the rest of the same game, with "
          "eyes open, because the signal changes from one day to another and from one person to another more than "
          "it changes with the state of the mind."),
    ("p", "**Artefacts.** Much of what reaches the electrodes does not come from the brain. Blinks and eye "
          "movements produce slow waves, between 0.5 and 6 Hz, which fall right in the Theta band; the jaw and "
          "forehead muscles produce fast activity, here measured between 25 and 45 Hz; a moving head shifts the "
          "electrodes on the skin. The game recognises these disturbances with the thresholds of today's "
          "calibration (half of the response to each gesture), with the gyroscope and accelerometer of the board "
          "and with the saturation limit, and in disturbed quarters of a second it neither measures nor rewards. "
          "In the Lantern the precautions are greater, because a blink on Fz and FCz could look like Theta: AF7 "
          "and AF8, above the eyes, act as sentinels, and if the mains hum on Fz or FCz grows more than 4 times "
          "over rest, a sign that the contact is getting worse, the reward is suspended."),
    ("p", "**What the board allows.** The Knight Board uses dry electrodes and a single reference, the ear-lobe "
          "clip. Without gel the contact with the skin is less stable and the signal is noisier than that of a "
          "laboratory EEG. The game takes this into account by comparing every measure with the rest of the same "
          "game instead of with published values, which would not hold with this board."),
    ("p", "**Design choices: 3-second average and rising thresholds.** From one second to the next the power "
          "estimated over a short window changes almost at random, and a reward that followed each single instant "
          "would switch on and off all the time. The reward therefore looks at the average of the last 3 seconds "
          "of clean signal, and after a disturbance it starts again only when at least half of those 3 seconds is "
          "clean; in exchange the response comes a few seconds late. The thresholds follow the principle of "
          "gradual reinforcement described for neurofeedback (Sitaram et al., 2017): what goes a little better "
          "than rest is rewarded, and the bar is raised when the reward becomes too easy. Each round has a floor, "
          "a quantile of the rest smoothed in the same way, which grows from one round to the next according to "
          "the level. The threshold starts from the higher of the floor and the threshold reached in the previous "
          "round; during the round it can only rise, when in the last 30 seconds the reward came more often than "
          "the target (55% of the time in Temari, 65% in the Lantern) by at least 15 points, and it never drops. "
          "The quantiles, the targets, the 3 seconds and the steps of the rise were tuned on trial recordings made during development: they are reasonable starting points, not optimal values."),
    ("h2", "Temari: the back-of-head Alpha"),
    ("p", "**What it measures.** The average Alpha power of O1, O2 and Pz, in the personal band. The reward comes "
          "when the average of the last 3 seconds exceeds the threshold and the ratio between the back-of-head "
          "Theta and Alpha stays below the value that during rest was exceeded in only 20% of the moments."),
    ("p", "**What the studies say.** The back-of-head Alpha is strongest in relaxed wakefulness and falls when the "
          "eyes open and the brain processes what it sees (Barry et al., 2007), or when attention engages with "
          "external stimuli or with a task (Foxe & Snyder, 2011; Klimesch, 1999). Studies of mindfulness "
          "meditation more often find Alpha and Theta higher than at rest, though not all of them do, and their "
          "methods differ a lot (Lomas et al., 2015); the first studies of zazen already described an Alpha that "
          "grows with eyes open in experienced practitioners (Kasamatsu & Hirai, 1966). In the passage from "
          "waking to sleep, on the other hand, Alpha falls and Theta rises (Klimesch, 1999)."),
    ("p", "**What the measure does not tell apart.** Rising Alpha is not a specific sign of stillness. It rises a "
          "lot when you close your eyes (Barry et al., 2007), and the reference rest is with eyes open: with eyes "
          "closed the reward would come without any change in the mind, so you play with your eyes open and a "
          "soft gaze. On wandering thoughts the studies do not agree: in some, with eyes closed and attention on "
          "the breath, a wandering mind lowers Alpha and raises Theta (Braboszcz & Delorme, 2011; "
          "Rodriguez-Larios & Alaerts, 2021); in another, with beginners, it raises Alpha (Rodriguez-Larios et "
          "al., 2021). The Temari reward therefore cannot tell alert stillness from distracted relaxation, nor "
          "from the first drowsiness until drowsiness raises Theta."),
    ("p", "**Design choices.** The brake for drowsiness uses the ratio between Theta and Alpha and not Theta "
          "alone: in meditation both often grow (Lomas et al., 2015), and a brake on Theta alone would stop "
          "precisely the successful moments, while the ratio rises when Theta grows and Alpha falls, as in "
          "drowsiness. The value of the brake, the highest 20% of the rest, is a choice. The ball does not move "
          "and changes colour slowly, and snow, tree and wind move little and slowly, because moving things in the "
          "visual field lower the back-of-head Alpha: a landscape that grew restless when Alpha is low could "
          "lower it even further. This is why the main signal is the sound. During the rest and the pauses the "
          "landscape always stays the same, so the reference is measured with the same stimulus."),
    ("h2", "Lantern: the concentration index"),
    ("p", "In the Lantern, concentrating means staying on a silent mental task instead of sliding into calm, "
          "drowsiness or wandering thoughts. The game measures it with an index that combines two signals, both "
          "expressed as z scores compared with the rest of the same game:"),
    ("nota", "index = Alpha weight × (− z of the back-of-head Alpha) + Theta weight × (z of the forehead Theta "
             "− z of the back-of-head Theta)"),
    ("p", "The first part grows when the back-of-head Alpha (O1, O2, Pz) falls below rest; the second when the "
          "Theta of Fz and FCz rises more than that of the back of the head. The reward comes when the average of "
          "the last 3 seconds of the index exceeds the threshold, as long as the back-of-head Theta does not "
          "exceed rest by one standard deviation (the brake for drowsiness), forehead and back of the head are "
          "clean, AF7 and AF8 see no blinks, there is no muscle effort and the forehead contact holds."),
    ("p", "**What the studies say about Alpha.** The back-of-head Alpha falls when the mind engages. According to "
          "Klimesch (1999) its faster part falls especially with semantic memory tasks, those that work on the "
          "meaning of words, such as searching for words or for items in a category; according to Foxe and Snyder "
          "(2011) Alpha works as a filter, rising over the areas that must ignore what comes from the senses and "
          "falling where processing is under way. With attention turned inward, however, the posterior Alpha can "
          "also rise (Benedek et al., 2014; Magosso et al., 2019), and mental arithmetic tends to make it rise: "
          "this is why the game suggests words or categories and advises against counting backwards."),
    ("p", "**What the studies say about Theta.** The frontal midline Theta, the 4-8 Hz wave that appears above "
          "the forehead in the middle, arises in the medial prefrontal cortex (Ishii et al., 1999) and grows with "
          "mental effort and with working memory, that is the ability to keep something in mind for a few seconds "
          "while using it (Klimesch, 1999; Mitchell et al., 2008). It also grows in meditation that gathers "
          "attention on an object (Aftanas & Golocheikine, 2001; Kubota et al., 2001), and Brandmeyer and Delorme "
          "(2020) used it as neurofeedback to train this kind of meditation. It is not clearly visible in everyone "
          "(Mitchell et al., 2008). Theta that rises over the whole head, especially at the back, goes instead "
          "with drowsiness and wandering thoughts (Braboszcz & Delorme, 2011; Rodriguez-Larios & Alaerts, 2021): "
          "this is why the index counts only the Theta that rises more at the front than at the back, and the "
          "brake uses the back-of-head Theta."),
    ("p", "**Measures tried and left out.** The engagement index, the ratio between Beta and the sum of Alpha and "
          "Theta on Cz and Fz (Pope et al., 1995), did not tell the task from rest in the trial recordings, and "
          "the game only records it. The ratio between Theta and Beta used in neurofeedback protocols for "
          "attention deficit hyperactivity disorder (ADHD) has a debated value even as a sign of that disorder "
          "(Arns et al., 2013), and in the trial recordings it rose during the tasks instead of falling. Blinks "
          "increase both with the effort of searching for words and with a wandering mind (Smilek et al., 2010), "
          "so they cannot act as a reward and serve only to recognise disturbances. The power between 12 and 15 "
          "Hz on Cz, the sensorimotor rhythm of other protocols, had no peak of its own in the trial recordings "
          "and followed Alpha."),
    ("p", "**Design choices: the personal weights.** At first the two parts weigh the same, because they are the "
          "two signs of mental engagement most cited in studies of groups of people and neither holds for "
          "everyone. The EEG measures that best follow attention, however, change from person to person: Fahimi "
          "et al. (2017) show this, for example, in children with ADHD, and the game takes up the principle, not "
          "the method. At every 30-second task trial, and at every block of the task test, the game measures by "
          "how many standard deviations the back-of-head Alpha fell and the Theta part rose compared with rest. "
          "The responses add up from game to game, weighted by the seconds of clean signal, and the estimate of "
          "each part is pulled towards a starting response that is the same for both and counts as two minutes "
          "of trials: with few trials the weights stay almost equal. The Alpha weight is 0.5 plus the difference "
          "between the two estimates, and neither part drops below 0.2. Trials with high back-of-head Theta, a "
          "sign of drowsiness, do not count, and the game uses the last 30 responses. All these numbers are "
          "choices."),
    ("p", "**Limits.** The studies do not take the meaning of the two parts of the index as settled, and the "
          "back-of-head Alpha also falls when you look around: the game keeps the gaze still on the lantern and "
          "suspends the reward during eye movements, but it cannot rule out every visual effect. The forehead "
          "Theta is small, and with dry electrodes it is close in frequency and in position to the disturbances "
          "from the eyes. The z is computed on about 30 seconds of rest, which give only a rough estimate of its "
          "variability. The index was chosen by analysing the trial recordings made during development; with other people "
          "and other tasks it may respond differently, and this is why the weights adapt."),
    ("h2", "Breath: the heartbeat wave"),
    ("p", "**What it measures.** The strap sends the heart rate per minute and, if it measures them, the "
          "intervals between one beat and the next (RR intervals, in milliseconds). From these the game derives "
          "the heartbeat wave of each breath, that is the difference between the highest and the lowest heart "
          "rate of that breath, and the coherence: the share of the variation in heart rate over the last two "
          "breaths that follows a regular wave with the period of the breath, once the slow drift is removed (from "
          "0 to 1; here the word means this measure, not the coherence indices of other programs). The reward "
          "comes for each breath in which the wave reaches the usual wave and the coherence is at least 0.7. When "
          "the intervals are true ones, the final report also computes the RMSSD, the square root of the mean of "
          "the squared differences between successive intervals: a measure that studies often use for the action "
          "of the vagus nerve on the heart, and which does not enter the reward."),
    ("p", "**What the studies say.** The heartbeat wave that follows the breath is called respiratory sinus "
          "arrhythmia (RSA). Breathing slowly, around 6 breaths per minute, the pace of the breath matches that of "
          "the reflexes that regulate blood pressure and the wave becomes much wider: this is the resonance on "
          "which heart rate variability biofeedback is based (Lehrer & Gevirtz, 2014; Lehrer et al., 2000). The "
          "resonance pace changes from person to person, in adults usually between 4.5 and 6.5 breaths per "
          "minute, and the recommended method for finding it counts among its main criteria precisely the range "
          "between the highest and the lowest heart rate and the synchrony between heartbeat and breath (Shaffer "
          "& Meehan, 2020), the two measures the game rewards. Training with this biofeedback over several weeks "
          "goes together with a reduction in reported stress and anxiety (Goessl et al., 2017) and, across 58 "
          "controlled studies, with small to moderate effects, larger for anxiety, depression and anger (Lehrer "
          "et al., 2020)."),
    ("p", "**What does not happen in a session.** During a session slow breathing clearly raises the RMSSD "
          "(Laborde et al., 2022; You et al., 2021), but the average heart rate changes little: according to a "
          "meta-analysis it does not fall significantly during the practice and falls slightly after the "
          "interventions, which often last several sessions (Shao et al., 2024). This is why the average heart "
          "rate is not the reward, and landscape, fireflies and stars are a mirror and an encouragement. On the "
          "ratio between in-breath and out-breath the results disagree: a longer out-breath increased heart rate "
          "variability and the sense of relaxation in one study (Van Diest et al., 2014), did not change heart "
          "rate and variability in two more recent studies at 6 breaths per minute (Meehan & Shaffer, 2024) and "
          "made no difference to anxiety in a twelve-week training (Birdee et al., 2023). The game therefore "
          "treats it as something to try on yourself, between an out-breath equal to the in-breath and one twice "
          "as long."),
    ("p", "**What the measure does not tell apart.** The size of the wave depends on the action of the vagus "
          "nerve, but also on how slowly and deeply you breathe (Grossman & Taylor, 2007): a wider wave does not "
          "by itself mean a calmer nervous system, and a very deep breath widens it for mechanical reasons. The "
          "coherence threshold rewards steady breathing that follows the moon more than forced breathing. With "
          "straps that send only the heart rate per minute, already averaged over several beats, the wave comes "
          "out smaller than it really is and the RMSSD is not reliable (chapter 2)."),
    ("p", "**Design choices.** The usual wave is the median of the last five sessions; on days when the wave is "
          "lower the reward goes to the best breaths of the session, those above the median of the last twelve. "
          "The coherence threshold of 0.7 lies between the values observed in the trial sessions when following "
          "the moon (0.8-0.95) and when breathing freely (0.3-0.5). The search for the breath alternates "
          "40-second stretches of the best breath known and of a nearby breath, and changes reference only after "
          "two wins: it is a shortened version of the standard protocols, which try each pace for about two "
          "minutes, and its reliability has not been checked. Evidence on how stable the resonance pace is over "
          "time is also still scarce (Shaffer & Meehan, 2020)."),
    ("p", "**The landscape and the resting heart rate.** The landscape compares the average heart rate of the "
          "last 10 seconds with your resting heart rate, the median of the listening phases of the sessions in "
          "which you felt calm. The game uses the median of several days because the resting heart rate changes "
          "from one day to another with sleep, tiredness or physical activity, and to follow a person's state "
          "averages over several days are recommended instead of single values (Buchheit, 2014). The rules for "
          "fireflies and stars (a new low of the last 3 minutes, a return of 7 beats down after a rise, 20 seconds "
          "in a row at rest) are design choices tuned on a few trial sessions; a firefly can also "
          "light up because of spontaneous swings in heart rate."),
    ("p", "**How to read the result.** The comparison between the heart rate during listening and that of the "
          "last minute should be read with caution: those who start out agitated tend to see their heart rate "
          "fall just by sitting still, with or without guided breathing. For a single session the agitation "
          "rating before and after says more; over time what counts is whether the starting agitation changes "
          "over the weeks, which is also what the training studies measure."),
    ("h2", "What each game trains and how to tell if it works"),
    ("p", "The reward compares each moment with your rest of that day, and the threshold adapts: a frequent reward "
          "on its own says little. What counts is how far the measure goes beyond rest within a game and how this "
          "gain changes over time, together with how you feel, which the game asks with the rating before and "
          "after."),
    ("tab", [
        "Game",
        "What it trains",
        "Sign within a game",
        "Sign over time",
    ], [
        [
            "Temari",
            "wakeful quiet: a calm but alert mind",
            "the back-of-head Alpha rises above rest in each round, more in the last ones; the brake for "
            "drowsiness rarely steps in",
            "over the weeks the gain over rest grows, or the ball fills with colour earlier in the round; the calm "
            "rating after the game rises",
        ],
        [
            "Lantern",
            "staying on a mental task",
            "the index rises above rest, the back-of-head Alpha falls, little drowsiness",
            "the gain grows or comes earlier; the task trial gives a clear response more often",
        ],
        [
            "Breath",
            "calming down with the breath",
            "many breaths with a wide and steady wave; agitation after is lower than before",
            "the starting agitation falls over the weeks; the usual wave stays stable or grows; the best breath "
            "settles",
        ],
    ], [2.4, 3.8, 5.2, 5.2]),
    ("p", "A trend is read over many games, played if possible at the same time of day and in similar "
          "conditions: the signal changes with sleep, coffee, the contact of the electrodes and the chosen level, "
          "and a single game says little. The comparison in «Progress» in the Diary, the last five games against "
          "the five before, is a first indication and not a proof. A growing reward should also be read with "
          "caution: it can grow because you are learning, but also because that day the rest was more restless "
          "and exceeding it was easier. What you train is recognising and finding a state again. Studies of "
          "brain-training programmes do not show improvements in attention, memory or intelligence in everyday "
          "life (Melby-Lervåg et al., 2016; Simons et al., 2016), and for neurofeedback the same question remains "
          "open (Thibault & Raz, 2017)."),
    ("h2", "Limits common to the three games"),
    ("ul", [
        "Thresholds, brakes, weights and reward rules were tuned on trial recordings made during development and have not yet been checked on a group of people.",
        "The board uses dry electrodes and a single reference, and its signal has not been compared with a "
        "laboratory EEG recorded at the same time.",
        "Artefacts are recognised with simple thresholds: some small disturbances may get through, and some clean "
        "stretches may be discarded.",
        "The link between the chosen measures and stillness, concentration or calm is documented in studies of "
        "groups of people, but no measure is specific: the same change can have different causes in different "
        "people.",
        "Ryōkan has not been tested in a controlled study, and the effectiveness of neurofeedback outside the "
        "session is still debated.",
    ]),
    ("h1", "9. Disturbances during play"),
    ("p", "When the game sees a disturbance, that quarter of a second is neither measured nor rewarded. During "
          "the round no warning appears, so as not to distract; in the pause the game says how much time was lost "
          "and to which disturbance above all. Just return to calm and stillness."),
    ("tab", [
        "Disturbance",
        "What the game saw",
    ], [
        [
            "an electrode lost contact",
            "the signal reached the limit of the board",
        ],
        [
            "head moving",
            "the gyroscope of the board sensed a movement",
        ],
        [
            "posture changed",
            "the head tilted more than 12 degrees compared with rest",
        ],
        [
            "tense muscles",
            "muscle activity (25-45 Hz) on half the electrodes or more",
        ],
        [
            "tense forehead or jaw",
            "muscle activity on one electrode",
        ],
        [
            "eyes moving",
            "slow waves (0.5-6 Hz) typical of blinks and eye movements; in the Lantern also those seen only by AF7 "
            "and AF8",
        ],
        [
            "forehead contact worse (Lantern)",
            "the mains hum on Fz or FCz rose more than 4 times over rest",
        ],
    ], [5.0, 11.6]),
    ("h1", "10. Saved data"),
    ("h2", "The diary"),
    ("p", "The «Diary» button on the start screen gathers the games of the person playing. Trial games without a "
          "headset and Breath sessions shorter than one minute are left out."),
    ("img", "diario.png", "The diary: games one by one, month calendar and progress"),
    ("ul", [
        "«Games» shows one game at a time, grouped by game (Temari, Lantern, Breath): date, length, the results "
        "and the explanation from the end screen, and the graph of the reward round by round or of the heart "
        "rate. The arrows, on screen or on the keyboard, move to the previous or next game. «Full report» opens "
        "the detailed report saved with the game.",
        "Under the graph there is a field for a personal note (for example «little sleep», «after dinner»): it "
        "is saved with the button, with Enter or by moving to another game, and it stays in the game's file.",
        "«Calendar» shows the month with a coloured dot for each game on the days you played, and the month's "
        "count. A click on a day lists its games; a click on a game opens it.",
        "«Progress» lines up the last twenty games of one kind: for Temari and Lantern the share of time with "
        "the reward, for Breath how much the heart rate changed from the listening to the last minute. Below, "
        "the ratings given before and after. A trend is read over many games: a single one says little.",
    ]),
    ("p", "Everything ends up in the data folder, **Documents\\Ryokan\\dati** if you have not chosen another one, "
          "in a subfolder for each person. Trials with the simulated or replayed signal go to folders ending in "
          "“-simulate” and do not mix with the real data. The “Open the data folder” button in Settings opens it."),
    ("tab", [
        "Path",
        "Contents",
    ], [
        [
            "<person>\\ryokan-temari\\YYYY-MM-DD\\partita_HHMMSS.csv",
            "Raw signal, rows as from the Knight Board (EEG, accelerometer, gyroscope, time, markers)",
        ],
        [
            "…\\partita_HHMMSS.json",
            "The context: montage, electrodes, clip, calibration used, contact check, level, thresholds and their "
            "adjustments, results of each round",
        ],
        [
            "…\\partita_HHMMSS_feedback.csv",
            "Every quarter of a second: phase, measure, threshold, reward, disturbance and reason, Alpha, Theta, "
            "the two parts of the Lantern index and the engagement index",
        ],
        [
            "…\\partita_HHMMSS_rapporto.png and .md",
            "The report: measure and threshold over time, back-of-head and forehead Alpha, mains hum minute by "
            "minute",
        ],
        [
            "<person>\\ryokan-lanterna\\…",
            "As above, for the Lantern",
        ],
        [
            "<person>\\ryokan-respiro\\…\\respiro_HHMMSS*",
            "Heartbeat (_battito.csv), intervals between beats (_rr.csv), EEG if the headset was worn, report",
        ],
        [
            "<person>\\ryokan-prova-compiti\\…",
            "The task test (developer mode)",
        ],
        [
            "<person>\\ryokan-contatto\\…",
            "The contact checks, with the raw signal",
        ],
        [
            "<person>\\prova-artefatti\\…",
            "The daily calibrations",
        ],
        [
            "<person>\\taratura_artefatti.json",
            "The calibration history",
        ],
        [
            "<person>\\ryokan_progressi.json",
            "Progress: seconds in colour, embroidery stitches, finished balls, bells, minutes of breathing, best "
            "breath, usual wave, heart rate at the start and end of each session",
        ],
    ], [7.4, 9.2]),
    ("p", "**The forehead and back-of-head comparison.** The Temari report shows how much the forehead Alpha "
          "(AF7, AF8) resembles the back-of-head Alpha. If the resemblance is high, part of what colours the ball "
          "could come from the eyes rather than from the back of the head."),
    ("h1", "11. Try without headset and developer mode"),
    ("p", "**Try without headset.** It can be chosen only with developer mode on (Settings). The game generates a fake signal with an Alpha wave and a few blinks. Holding "
          "down R the simulated mind calms down (Alpha grows), with F it concentrates (forehead Theta and Beta "
          "rise), with S it gets drowsy (back-of-head Theta rises). In the simulated calibration the gestures "
          "appear by themselves at each beep; the N key makes it “forget” them, to see how the game asks you to "
          "repeat a step. It is useful to see how the game works, or to show it. In Breath it simulates the EEG "
          "(same keys) and selects the “Simulated (trial)” heartbeat by itself, a fake heartbeat that follows the "
          "moon; the ↑ and ↓ arrows raise or lower it, and once released they hold it where it is. A real strap can be used too. “Simulated (trial)” appears only in developer mode. At the top, in the middle of the bar, the label “TRIAL "
          "WITHOUT HEADSET” reminds you that the signal is fake; when replaying a recording the label is "
          "“REPLAY”."),
    ("p", "**Developer mode.** It lets you replay saved recordings, test which mental task works best for you and "
          "check whether the reward really follows the mind. It is turned on in Settings and adds:"),
    ("ul", [
        "**Replay a recording**: the game reads back a real recording as if it were live. In Settings, “Replay” "
        "chooses the recording: each click moves to the previous one.",
        "**Task test**: from the game choice, five 2-minute blocks looking at the still lantern (rest, words "
        "with a letter, things in a category, numbers backwards, rest again). The report says which task raises "
        "your Lantern index most (fall of back-of-head Alpha and forehead Theta relative to the back of the "
        "head) and, if the difference is clear, a button sets it as the Lantern task. It also shows how your "
        "Alpha moves with each task, and the second rest says whether the signal changed during the test. If a "
        "large part of the test was discarded for blinks, the report says so: counting and searching for words "
        "makes you blink more, and it is better to keep your gaze still on the lantern or to half-close your "
        "eyes. A single test is only indicative: it is worth repeating it on different days.",
        "**Honesty test**: in the next game the ball follows the recorded rewards of a previous game, not your "
        "mind. At the end the game asks whether the ball was really following you. It serves to understand how "
        "far one notices the difference; the answer is saved with the game.",
    ]),
    ("h1", "12. Common problems"),
    ("tab", [
        "Problem",
        "What to do",
    ], [
        [
            "“Cannot connect the board”",
            "Board on, cable plugged in, no other app open on the same port (the NeuroPawn Visualizer included). "
            "Check the port in Settings: the ports found appear beside it. On Linux: permission on the serial port "
            "(dialout group).",
        ],
        [
            "Many electrodes “does not feel the teeth” or “saturated”",
            "Move the hair under the spikes, press the headset lightly, add gel; check the ear clip.",
        ],
        [
            "High hum on almost all electrodes",
            "Unplug the laptop charger, check the clip and the wires in the board. If the contact check says that "
            "the hum is at the other frequency, change “Mains 50/60 Hz” in Settings.",
        ],
        [
            "The reward almost never comes, or almost always",
            "In the first rounds it is normal for the reward to be rare: the threshold starts from your rest. Try "
            "the Easy level, or Hard if it always comes. If many stretches are disturbed, redo the calibration or "
            "the contact check.",
        ],
        [
            "The Bluetooth strap is not found",
            "Computer Bluetooth on, strap worn and moistened, no other app (or phone) connected to the strap.",
        ],
        [
            "The ANT+ strap is not found",
            "Stick plugged in before pressing Start; on Windows the WinUSB driver installed with Zadig; Garmin "
            "Express and Zwift closed. If “Access denied” appears, another program is holding the stick: close it, "
            "or unplug and replug the stick.",
        ],
        [
            "The ANT+ stick receives few beats",
            "Check the Wi-Fi channel: if it is 10, 11 or 12, move the router to a channel between 1 and 5, use 5 "
            "GHz or turn Wi-Fi off while you play (chapter 2, Heart-rate strap). Keep the stick close to the strap.",
        ],
        [
            "The game stops: “The signal stopped”",
            "Check the USB cable and that the board is on and charged, then R to reconnect it. The game resumes by "
            "itself when the data come back.",
        ],
        [
            "The window does not open",
            "Windows: start “Ryokan (con messaggi).bat” and read the error, or %APPDATA%\\Ryokan\\errori.log. macOS: "
            "Ryokan.command. Linux: start Ryokan.sh from a terminal.",
        ],
        [
            "macOS says that the application is damaged",
            "See chapter 3, macOS: the xattr command.",
        ],
        [
            "No sound",
            "Volume in Settings; the ambient sounds can be turned off without turning off the others.",
        ],
    ], [5.2, 11.4]),
    ("h2", "Reporting a problem or an idea"),
    ("p", "«Report a problem», in «How to play» and in «Credits», prepares the technical information the "
          "developer needs: version, system, settings and the last program errors, cleaned of names and folders. "
          "You see the whole text before it leaves the game, and it contains no game data. It opens on GitHub "
          "(github.com/ryokan-game/ryokan), where reports are public and an account is needed, or in an email to "
          "ryokan@spaceof.info, or it is saved to a file."),
    ("p", "If the developer asks for the data of a game to understand a problem, the Diary has «Send to the "
          "developer». The game explains what the archive contains, asks for explicit consent and prepares a .zip "
          "file without name, notes, dates and times; you attach the file to an email yourself. EEG and "
          "heart-rate recordings may concern health: the details are in «Data notice», in the Credits. Never "
          "attach game files on GitHub."),
    ("h1", "13. Licence, credits and acknowledgements"),
    ("p", "Ryōkan © 2026 Davide Casciano. The code is distributed under the [PolyForm Noncommercial "
          "1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) licence: it may be used, studied, "
          "modified and shared for non-commercial purposes (personal use, study, research, non-profit "
          "organisations), crediting the author. Texts, translations, guide and original graphics are licensed "
          "under [Creative Commons Attribution-NonCommercial-ShareAlike "
          "4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (CC BY-NC-SA 4.0). Commercial use requires "
          "the author's permission. The code was written and reviewed with the assistance of LLMs (Claude, "
          "Anthropic)."),
    ("p", "Ryōkan works with the **NeuroPawn Knight Board**, designed by NeuroPawn and its founder **Abdallah "
          "Alwan**: [www.neuropawn.tech](https://www.neuropawn.tech/), [Discord](https://discord.gg/Z4nXJreqXu) "
          "community. Ryōkan is an independent project."),
    ("ul", [
        "Images: calligraphy by Ryōkan Taigu and four prints by Utagawa Hiroshige, The Metropolitan Museum of "
        "Art, public domain (CC0).",
        "Sounds: Jnn (CC BY 2.1 JP), Membeth (CC0), Glaneur de sons (CC BY 3.0), from Wikimedia Commons.",
        "Fonts: Shippori Mincho and Source Sans 3, SIL Open Font License 1.1.",
        "Libraries: BrainFlow (MIT), pygame-ce (LGPL 2.1), NumPy (BSD), Matplotlib (PSF-style), Pillow "
        "(MIT-CMU), Bleak (MIT), pySerial (BSD), openant (MIT), pyusb (BSD) and their dependencies; in the "
        "portable version also Python (PSF).",
        "Poems by Ryōkan (public domain), translated for the game.",
    ]),
    ("p", "The full list, with authors, titles and links, is in the file CREDITS_EN.md."),
    ("h2", "Contact"),
    ("p", 'For questions, ideas and problems: ryokan@spaceof.info, or the issues on GitHub (github.com/ryokan-game/ryokan); from the game, with «Report a problem» (chapter 12).'),
    ("h2", "Examples of reference literature"),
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
