# Ryōkan 良寛

Games of stillness and attention with the mind and the heart, in the village of the monk Ryōkan. For the NeuroPawn Knight Board EEG and a chest heart rate sensor.

### ⬇ [Download Ryōkan for Windows, Linux and macOS](https://github.com/ryokan-game/ryokan/releases/latest)

Portable packages with everything included, nothing to install: on that page open **Assets** and choose the file for your system.

**NeuroPawn Knight Board**: <https://www.neuropawn.tech/> · community: <https://discord.gg/Z4nXJreqXu>

- **Temari** (stillness): a temari is a hand-embroidered ball. It stays still on the horizon and fills with colour while the Alpha at the back of the head (O1, O2, Pz) stays high compared with your rest; snow and wind settle as the mind does.
- **Lantern** (concentration): a paper lantern standing still in the middle lights up while the mind stays on a small silent task, that is when the Alpha at the back of the head falls and frontal Theta rises more than back-of-head Theta. The weight of the two measures adapts to you game after game. Every 15 seconds of good light a bell rings.
- **Breath** (heart-rate biofeedback): follow the moon guiding your breath, or find your own way to calm down. With a heart-rate strap the landscape answers your heartbeat, fireflies and stars mark the moments when the heart slows, and at the end you see how your heart rate changed. The headset is not needed; if you wear it, the report also shows how the brain waves changed during the session.
- **Diary**: your games one by one, a calendar of the days you played and the progress over time, with a personal note for each game, and the collection of embroidered balls.

Interface in Italian, English, French and Spanish. Works on screens from 800×600 to 4K, windowed or full screen
(F11). The full guide is `Ryokan_Guide_EN.pdf` (Italian `Guida_Ryokan_IT.pdf`, French `Guide_Ryokan_FR.pdf`, Spanish
`Guia_Ryokan_ES.pdf`).

## Screenshots

<p>
<img src="docs/screenshots/title.jpg" alt="Title screen" title="Title screen" width="49%">
<img src="docs/screenshots/temari.jpg" alt="Temari: the ball fills with colour while the mind is still" title="Temari: the ball fills with colour while the mind is still" width="49%">
<img src="docs/screenshots/lantern.jpg" alt="Lantern: the light grows while the mind stays on the task" title="Lantern: the light grows while the mind stays on the task" width="49%">
<img src="docs/screenshots/breath.jpg" alt="Breath: the moon guides the breath, the graph shows the heart wave" title="Breath: the moon guides the breath, the graph shows the heart wave" width="49%">
<img src="docs/screenshots/temari-end.jpg" alt="End of a Temari game, with a poem by Ryōkan" title="End of a Temari game, with a poem by Ryōkan" width="49%">
<img src="docs/screenshots/diary.jpg" alt="Diary: games, calendar, progress and collection" title="Diary: games, calendar, progress and collection" width="49%">
</p>

## What Ryōkan is, and what it is not

Ryōkan rests on published studies and says where. Each game rewards a measure that the literature links to the
state it trains: back-of-head Alpha for calm alertness, frontal Theta together with falling back-of-head Alpha for
attention on a task, and the heartbeat wave with slow breathing for Breath. The guide cites the studies behind each
choice and says when a number (a threshold, a duration, a weight) is a design choice rather than a finding.

It does not promise more than those studies allow. It does not claim to train the brain, raise intelligence, treat
anxiety or teach meditation, and it does not sum up a session as a calm or focus score: the studies show that the
same wave can mean different things (more Theta can be attention or drowsiness). The reports compare each session
only with your own rest, explain the most common possibilities in plain words and leave the judgement to you.
Stretches of signal disturbed by eyes, muscles and movement are detected and left out, and an honesty test (in developer mode) checks
that the reward really follows the mind and not chance. The game works offline and recordings stay on your computer.

## What you need

- **Computer**: Windows 10 or 11 64-bit, 64-bit Linux (x86_64) or macOS. A USB port, a screen of 800×600 or more. While playing, use the laptop on battery (NeuroPawn's advice).
- **EEG**: NeuroPawn Knight Board in the **IMU** variant (8 channels and motion sensor), rigid NeuroPawn headset (sizes S 48-52, M 52-58, L 58-64 cm), spiked dry electrodes, with gel, or gold cups with paste, ear-lobe clip, USB-C data cable. Positions: O1, O2, Pz, Cz, Fz, AF7, AF8, FCz (Cz, AF7 and AF8 can be left out).
- **Heart-rate strap** (for the biofeedback of Breath; without it the moon guides the breath without reward): any strap with the standard Bluetooth heart-rate service (Bluetooth Low Energy), or an ANT+ strap with an ANT+ USB stick. Tested over Bluetooth and ANT+ (CooSpo stick): Polar H10, recommended because it sends the true intervals between beats, and Magene H303. With ANT+, if the stick receives few beats, move Wi-Fi to a channel between 1 and 5 (see the guide).

## Portable versions (nothing to install)

- **Windows**: unzip `Ryokan-1.3.0-windows.zip` (right click, "Extract All"), then double-click `Ryokan.bat`. If it does not start, `Ryokan (con messaggi).bat` shows the error.
- **Linux**: `chmod +x Ryokan-1.3.0-linux-x86_64.run`, then `./Ryokan-1.3.0-linux-x86_64.run`: it unpacks into a folder and starts with `Ryokan.sh`. To read the board you need permission on the serial port (usually the `dialout` group).
- **macOS**: unzip the file for your processor (`arm64` for Macs with Apple chips, `x86_64` for Intel ones) and open `Ryokan.app`. The first time macOS may block it because it is not signed: see `LEGGIMI-macOS.txt`.

Settings are kept in `%APPDATA%\Ryokan` on Windows and in `~/.config/ryokan` on Linux and macOS, so a new
version finds them (the first time it also picks up those of an earlier version); game data in `Documents/Ryokan/dati`.

## Command-line version (Python 3.10 or later)

```
cd Ryokan
python -m pip install .        # installs missing libraries (BrainFlow stays at 5.23.0)
ryokan                         # or: python -m ryokan
```

It can also be started without installing, from the `Ryokan` folder: `python -m ryokan`.

## Reports and contact

Problems and ideas can be reported from the game ("Feedback" button) or at
<https://github.com/ryokan-game/ryokan/issues>. The game prepares the technical information and never sends game
data on its own. Contact: ryokan@spaceof.info.

## Licence

© 2026 Davide Casciano. The code is licensed under the PolyForm Noncommercial License 1.0.0 (`LICENSE.txt`): it may
be used, studied, modified and shared for non-commercial purposes. Texts, translations, guides and original
artwork are CC BY-NC-SA 4.0 (`LICENSE-CC-BY-NC-SA-4.0.txt`). Commercial use requires the author's permission.
Third-party resources and libraries, with their licences, are listed in `CREDITS_EN.md`.

Ryōkan is a game and a tool for personal exploration, not a medical device, and not a way to learn meditation: it
draws on themes of Eastern meditation practices, but EEG studies of the different meditation practices are still in
progress, and neurofeedback applied to meditation often risks diverting the practice.
