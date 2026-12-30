# Ryōkan 良寛

Juegos de calma y de atención con la mente y el corazón, en la aldea del monje Ryōkan. Para la placa EEG NeuroPawn Knight Board y una banda de pecho para el pulso.

**NeuroPawn Knight Board**: <https://www.neuropawn.tech/> · comunidad: <https://discord.gg/Z4nXJreqXu>

- **Temari** (quietud): el temari es una pelota bordada a mano. Se queda quieta en el horizonte y se llena de color mientras el Alfa de la nuca (O1, O2, Pz) se mantiene alto respecto a tu reposo; la nieve y el viento se calman con la mente.
- **Farol** (concentración): un farol de papel quieto en el centro se enciende mientras la mente sigue en una pequeña tarea silenciosa, es decir, cuando el Alfa de la nuca baja y la Theta de la frente sube más que la de la nuca. El peso de las dos medidas se adapta a ti partida tras partida. Cada 15 segundos de buena luz suena una campanilla.
- **Respiración** (biofeedback del latido): sigue la luna que guía la respiración, o busca tu propia manera de calmarte. Con una banda cardíaca el paisaje responde al latido, luciérnagas y estrellas marcan los momentos en que el corazón se frena, y al final ves cómo ha cambiado tu pulso. El casco no hace falta; si lo llevas, el informe muestra también cómo cambiaron las ondas del cerebro durante la sesión.
- **Diario**: tus partidas una a una, un calendario de los días de juego y la evolución en el tiempo, con una nota personal para cada partida, y la colección de pelotas bordadas.

Interfaz en italiano, inglés, francés y español. Funciona en pantallas de 800×600 a 4K, en ventana o a pantalla
completa (F11). La guía completa es `Guia_Ryokan_ES.pdf` (en italiano `Guida_Ryokan_IT.pdf`, en inglés
`Ryokan_Guide_EN.pdf`, en francés `Guide_Ryokan_FR.pdf`).

## Qué es Ryōkan, y qué no es

Ryōkan se basa en estudios publicados y dice cuáles. Cada juego premia una medida que la literatura relaciona con el
estado que entrena: el Alfa de la nuca para la calma atenta, la Theta de la frente junto con el Alfa de la nuca que
baja para la atención en una tarea, y la onda del latido con la respiración lenta para la Respiración. La guía cita
los estudios de cada elección y dice cuándo un número (un umbral, una duración, un peso) es una elección de diseño y
no un resultado.

No promete más de lo que esos estudios permiten. No dice entrenar el cerebro, aumentar la inteligencia, curar la
ansiedad ni enseñar a meditar, y no resume la sesión en una puntuación de calma o de concentración: los estudios
muestran que la misma onda puede significar cosas distintas (más Theta puede ser atención o somnolencia). Los
informes comparan cada sesión solo con tu reposo, explican con palabras sencillas las posibilidades más comunes y te
dejan el juicio a ti. Los tramos de señal perturbados por ojos, músculos y movimientos se reconocen y se excluyen, y
una prueba de honestidad (en el modo desarrollador) comprueba que el premio sigue de verdad a la mente y no al azar. El juego funciona sin
internet y las grabaciones se quedan en tu ordenador.

## Qué hace falta

- **Ordenador**: Windows 10 u 11 de 64 bits, Linux de 64 bits (x86_64) o macOS. Un puerto USB, una pantalla de 800×600 o más. Mientras juegas, usa el portátil con batería (indicación de NeuroPawn).
- **EEG**: NeuroPawn Knight Board en la variante **IMU** (8 canales y sensor de movimiento), casco rígido NeuroPawn (tallas S 48-52, M 52-58, L 58-64 cm), electrodos de puntas en seco, con gel o copas doradas con pasta, pinza en el lóbulo, cable USB-C de datos. Posiciones: O1, O2, Pz, Cz, Fz, AF7, AF8, FCz (Cz, AF7 y AF8 se pueden no montar).
- **Banda cardíaca** (para el biofeedback de la Respiración; sin ella la luna guía la respiración sin premio): cualquier banda con el servicio estándar Bluetooth del latido (Bluetooth Low Energy), o una banda ANT+ con una llave USB ANT+. Probadas por Bluetooth y por ANT+ (llave CooSpo): Polar H10, recomendada porque envía los intervalos reales entre latidos, y Magene H303. Con ANT+, si la llave recibe pocos latidos, pon el wifi en un canal entre 1 y 5 (ver la guía).

## Versiones portátiles (nada que instalar)

- **Windows**: descomprime `Ryokan-1.3.0-windows.zip` (clic derecho, «Extraer todo»), luego doble clic en `Ryokan.bat`. Si no arranca, `Ryokan (con messaggi).bat` muestra el error.
- **Linux**: `chmod +x Ryokan-1.3.0-linux-x86_64.run`, luego `./Ryokan-1.3.0-linux-x86_64.run`: se extrae en una carpeta y se inicia con `Ryokan.sh`. Para leer la placa hace falta permiso en el puerto serie (normalmente el grupo `dialout`).
- **macOS**: descomprime el zip de tu procesador (`arm64` para los Mac con chip Apple, `x86_64` para los Intel) y abre `Ryokan.app`. La primera vez macOS puede bloquearlo porque no está firmado: ver `LEGGIMI-macOS.txt`.

Los ajustes se guardan en `%APPDATA%\Ryokan` en Windows y en `~/.config/ryokan` en Linux y macOS, así que una
versión nueva los encuentra (la primera vez toma también los de una versión anterior); los datos de las partidas en
`Documentos/Ryokan/dati`.

## Versión de línea de comandos (Python 3.10 o más reciente)

```
cd Ryokan
python -m pip install .        # instala las librerías que faltan (BrainFlow se queda en 5.23.0)
ryokan                         # o bien: python -m ryokan
```

También se puede iniciar sin instalar, desde la carpeta `Ryokan`: `python -m ryokan`.

## Comentarios y contacto

Los problemas y las ideas se comunican desde el juego (botón «Comentarios») o en
<https://github.com/ryokan-game/ryokan/issues>. El juego prepara la información técnica y nunca envía por sí solo
los datos de las partidas. Contacto: ryokan@spaceof.info.

## Licencia

© 2026 Davide Casciano. El código tiene la licencia PolyForm Noncommercial 1.0.0 (`LICENSE.txt`): se puede usar,
estudiar, modificar y compartir con fines no comerciales. Textos, traducciones, guías y gráfica original tienen la
licencia CC BY-NC-SA 4.0 (`LICENSE-CC-BY-NC-SA-4.0.txt`). Para un uso comercial hace falta el permiso del autor.
Recursos y librerías de terceros, con sus licencias, en `CREDITOS_ES.md`.

Ryōkan es un juego y una herramienta de exploración personal, no un dispositivo médico, y no sirve para aprender a
meditar: se inspira en los temas de las prácticas de meditación orientales, pero los estudios EEG sobre las
distintas prácticas meditativas siguen en curso, y el neurofeedback aplicado a la meditación a menudo corre el
riesgo de desviar la práctica.
