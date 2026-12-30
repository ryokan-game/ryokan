# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: CC-BY-NC-SA-4.0
"""Contenido de la guía en español (ver strumenti/guida_docx.py)."""

TITOLO = "Ryōkan"
SOTTOTITOLO = "Guía de instalación y uso, versión 1.3.0"
PAGINA = "página"
RIGHE_FRONTESPIZIO = [
    "Juegos de calma y de atención con la mente y el corazón, en la aldea del monje Ryōkan. Para la placa EEG NeuroPawn Knight Board y una banda de pecho para el pulso.",
    "Davide Casciano, diciembre de 2026. Código: PolyForm Noncommercial 1.0.0; textos y guía: CC BY-NC-SA 4.0.",
    "Funciona con NeuroPawn Knight Board: [neuropawn.tech](https://www.neuropawn.tech/) · comunidad de Discord: "
    "[discord.gg/Z4nXJreqXu](https://discord.gg/Z4nXJreqXu)",
]
FOTO_FRONTESPIZIO = "01_titolo.png"
INDICE_TITOLO = "Índice"
INDICE_AGGIORNA = "Haz clic derecho aquí y elige «Actualizar campos» para ver el índice."

BLOCCHI = [
    ("h1", "1. Qué es Ryōkan"),
    ("p", "Ryōkan lee la actividad eléctrica del cerebro (el **EEG**, electroencefalograma) con la placa "
          "NeuroPawn Knight Board y la convierte en un juego. Es un **neurofeedback**: ves y oyes, momento a "
          "momento, una medida de tu cerebro, y aprendes por ensayo y error a moverla en la dirección que el "
          "juego premia. El juego Respiración es en cambio un **biofeedback**: lo mismo con una señal del cuerpo, "
          "el latido del corazón."),
    ("p", "El nombre viene de Ryōkan Taigu (1758-1831), monje zen y poeta japonés que en sus poemas cuenta que "
          "jugaba a la pelota con los niños de la aldea. La pelota es un **temari**, una pelota bordada a mano, "
          "que da nombre al primer juego. Los juegos son tres:"),
    ("ul", [
        "**Temari (quietud).** Entrena un estado de quietud alerta. La pelota bordada se colorea cuando crece el "
        "Alfa de la nuca, una onda que suele aumentar cuando la mente se aquieta. El tiempo en color borda una "
        "flor en la pelota: las pelotas terminadas forman una colección.",
        "**Farol (concentración).** Entrena la capacidad de mantener la mente en una tarea. Un farol de papel "
        "está quieto en el centro: mientras la mente sigue en una pequeña tarea silenciosa la llama sube, y "
        "cada tramo de buena luz hace sonar una campanilla.",
        "**Respiración.** Ayuda a calmarse con la respiración. Una luna se abre y se cierra con el ritmo de la "
        "respiración. Con una banda cardíaca el juego premia las respiraciones en las que el latido sube y baja "
        "amplio y regular junto con la respiración, y busca la respiración que más amplía esta onda. El casco "
        "no hace falta.",
    ]),
    ("nota", "**Advertencia.** Ryōkan es un juego y una herramienta de exploración personal, no un dispositivo "
             "médico: no diagnostica ni cura. Se inspira en los temas de las prácticas de meditación orientales, "
             "pero no enseña a meditar: los estudios EEG sobre las distintas prácticas meditativas siguen en curso, "
             "y el neurofeedback aplicado a la meditación puede desviar la práctica. Enseña a reconocer y recuperar "
             "un estado; los estudios no muestran que juegos como este mejoren la atención o la inteligencia en la "
             "vida cotidiana (Melby-Lervåg et al., 2016; Simons et al., 2016)."),
    ("h2", "Palabras que aparecen a menudo"),
    ("tab", [
        "Palabra",
        "Qué quiere decir, en palabras sencillas",
    ], [
        [
            "Alfa",
            "Onda del cerebro de unas 8-12 oscilaciones por segundo (hercios, Hz). Suele ser más fuerte en la nuca "
            "cuando uno está relajado y la mirada es suave; baja con la atención dirigida hacia fuera.",
        ],
        [
            "Theta",
            "Onda más lenta, 4-8 Hz. En la frente, en el centro, sube con el esfuerzo mental; en toda la cabeza, "
            "sobre todo detrás, sube con la somnolencia y con la mente que divaga.",
        ],
        [
            "Beta",
            "Ondas más rápidas, aquí 13-22 Hz, ligadas a la actividad y al esfuerzo mental.",
        ],
        [
            "Índice de implicación",
            "La relación entre la Beta y la suma de Alfa y Theta en el centro de la cabeza (Cz y Fz). En los "
            "estudios sube cuando la mente trabaja en una tarea; el juego solo lo registra (capítulo 8).",
        ],
        [
            "µV (microvoltio)",
            "Millonésimas de voltio: la unidad con que se mide la señal de los electrodos.",
        ],
        [
            "Umbral",
            "El valor que la medida debe superar para obtener el premio. El juego lo elige a partir de tu reposo y "
            "lo sube un poco en cada ronda (capítulo 6).",
        ],
        [
            "Artefacto o perturbación",
            "Señal que no viene del cerebro: parpadeos, mandíbula, movimientos de la cabeza, un electrodo que se "
            "suelta. En los tramos perturbados no hay premio.",
        ],
        [
            "Calibración del día",
            "Unos gestos guiados (parpadear, tragar…) con los que el juego aprende cómo aparecen hoy las "
            "perturbaciones en tu señal.",
        ],
        [
            "Ronda",
            "Un tramo de juego de unos minutos. Una partida suele tener 3 rondas con una pausa entre una y otra.",
        ],
        [
            "Zumbido de red",
            "La perturbación de la corriente eléctrica de casa, a 50 Hz en Europa y a 60 Hz en Norteamérica. Si "
            "crece en un electrodo, ese contacto está empeorando.",
        ],
        [
            "Onda del latido",
            "Cuánto sube el latido al inspirar y baja al espirar, en latidos por minuto (por ejemplo de 60 a 70 y "
            "vuelta: onda 10). Se explica en el capítulo 7, Respiración.",
        ],
        [
            "HRV",
            "Variabilidad del latido: cuánto cambia el tiempo entre un latido y el siguiente.",
        ],
        [
            "Pico Alfa",
            "La frecuencia a la que tu Alfa es más fuerte, normalmente entre 8 y 12 Hz. El juego construye las "
            "bandas alrededor de este pico.",
        ],
        [
            "Desviación estándar, z",
            "La desviación estándar dice cuánto se alejan normalmente de la media los valores del reposo; z dice "
            "cuántas desviaciones estándar está un valor por encima o por debajo de la media del reposo.",
        ],
        [
            "Cuantil",
            "El valor por debajo del cual cae una determinada parte de los momentos del reposo: el cuantil 0,70 es "
            "más alto que el 70% de esos momentos.",
        ],
        [
            "RSA",
            "Arritmia sinusal respiratoria: el latido que sube al inspirar y baja al espirar. Es la onda del "
            "latido.",
        ],
        [
            "Resonancia",
            "El ritmo de respiración, en los adultos normalmente entre 4,5 y 6,5 por minuto, al que la onda del "
            "latido se hace más amplia.",
        ],
        [
            "RMSSD",
            "Medida de la variabilidad entre un latido y el siguiente, en milisegundos, ligada a la acción del "
            "nervio vago. Solo se calcula con las bandas que envían los intervalos reales.",
        ],
    ], [4.0, 12.6]),
    ("h1", "2. Qué hace falta"),
    ("h2", "Ordenador"),
    ("ul", [
        "**Sistema**: Windows 10 u 11 de 64 bits, Linux de 64 bits (x86_64) o macOS (chip Apple o Intel). Para "
        "cada uno hay una versión portátil, que no pide instalar nada (capítulo 3); las versiones para Windows "
        "y Linux se han probado, la de macOS no. Con Python 3.10 o más reciente el juego se inicia también "
        "desde la línea de comandos (capítulo 4).",
        "**Puertos**: un puerto USB para la placa (el cable incluido es USB-C en los dos extremos; para un "
        "puerto USB-A hace falta un adaptador o un cable adecuado, siempre que transmita datos y no solo "
        "corriente). Para la banda cardíaca: Bluetooth 4.0 o más reciente (Bluetooth Low Energy), que tienen "
        "casi todos los portátiles recientes, o un segundo puerto USB para una llave ANT+.",
        "**Pantalla**: desde 800×600; la medida de referencia es 1366×768, y el juego se ha probado hasta 4K.",
        "**Seguridad**: según la documentación de NeuroPawn, la placa no debe conectarse a aparatos enchufados "
        "a la red eléctrica mientras los electrodos están en la cabeza. Con un portátil: desenchufar el "
        "cargador durante el juego.",
    ]),
    ("h2", "Placa y casco NeuroPawn"),
    ("p", "Fuentes: documentación oficial (docs.neuropawn.tech) y sitio del fabricante (neuropawn.tech)."),
    ("ul", [
        "**Placa NeuroPawn Knight Board, variante IMU**: 8 canales EEG y un sensor de movimiento de 9 ejes "
        "(acelerómetro, giroscopio, magnetómetro) en la placa. El juego usa el acelerómetro y el giroscopio "
        "para reconocer los movimientos de la cabeza. La Knight Board sin IMU no está prevista. En el sitio la "
        "variante IMU se vende como producto aparte: quien compre el kit debe comprobar que tiene esa.",
        "**Casco rígido NeuroPawn**, construido sobre el sistema 10-10, en tres tallas según el contorno de la "
        "cabeza: pequeña 48-52 cm, mediana 52-58, grande 58-64. Es rígido, así que las posiciones son las "
        "mismas de una vez a otra.",
        "**Electrodos**: hasta 8. El kit «Biopotential» contiene 8 electrodos secos de puntas (atraviesan el "
        "pelo y se usan en seco), 4 electrodos «comfort» que no registran y sirven para equilibrar el casco (en "
        "las posiciones C5, F5, C6 y F6), pasta conductora, una pinza para el lóbulo de la oreja y el cable "
        "USB-C. Como alternativa se pueden usar las puntas con una gota de gel, o las copas doradas (se venden "
        "aparte) con pasta o gel; después hay que limpiar los electrodos, porque el gel seco estropea el "
        "recubrimiento.",
        "**Pinza en el lóbulo**: es la referencia común (entrada COMM de la placa). En el juego se indica en "
        "qué oreja está puesta.",
    ]),
    ("foto2", [
        ("casco_1.jpg", "El casco montado, visto desde arriba: la placa sobre la cabeza, los cables hacia los electrodos, la "
         "correa bajo la barbilla y la pinza para el lóbulo."),
        ("casco_3.jpg", "La placa fijada sobre el casco, con los cables de colores que bajan a los electrodos."),
    ]),
    ("foto2", [
        ("casco_4.jpg", "El casco visto de lado: las puntas de los electrodos sobresalen en el interior de la carcasa."),
        ("casco_2.jpg", "El casco con la correa bajo la barbilla; a la derecha los cables que van a la placa."),
    ]),
    ("h2", "Las posiciones del casco"),
    ("tab", [
        "Canal de la placa",
        "Posición",
        "Para qué sirve",
    ], [
        [
            "1, 2, 3",
            "O1, O2, Pz (nuca)",
            "El Alfa que colorea la pelota; en el Farol el Alfa que debe bajar y la Theta de comparación",
        ],
        [
            "5, 8",
            "Fz, FCz (frente, en el centro)",
            "La Theta de la frente, una de las dos partes del índice del Farol",
        ],
        [
            "4",
            "Cz (centro de la cabeza)",
            "Músculos tensos; registra el índice de implicación, que no entra en el premio",
        ],
        [
            "6, 7",
            "AF7, AF8 (sobre los ojos)",
            "Centinelas de los parpadeos y de los movimientos de los ojos",
        ],
        [
            "-",
            "C5, F5, C6, F6",
            "Electrodos «comfort»: sujetan el casco y no registran",
        ],
    ], [3.6, 5.0, 8.0]),
    ("img", "04_casco.png", "La pantalla «El casco»: en rojo las posiciones de la nuca que colorean la pelota, en gris claro las "
            "almohadillas comfort."),
    ("h2", "Qué electrodos hacen falta y por qué"),
    ("p", "Durante el juego se registran y se guardan todos los electrodos montados, aunque no tienen el mismo "
          "peso. En el Temari el premio viene de la nuca; en el Farol, de la nuca, donde el Alfa debe bajar, y de "
          "la frente (Fz, FCz) comparada con la nuca. Los demás canales sirven para reconocer las perturbaciones, "
          "para los informes y para investigaciones futuras que quizá quieras hacer con tus datos. La Respiración "
          "no usa ningún electrodo."),
    ("tab", [
        "Electrodo",
        "Durante el juego",
        "Si no está montado",
    ], [
        [
            "O1, O2, Pz (nuca)",
            "Imprescindibles en los dos juegos EEG. En el Temari su Alfa colorea la pelota y la relación "
            "Theta/Alfa señala la somnolencia; en el Farol su Alfa es una de las dos partes del índice, y su Theta "
            "es el término de comparación de la frente y el freno para la somnolencia.",
            "No se pueden quitar.",
        ],
        [
            "Fz, FCz (frente, en el centro)",
            "Imprescindibles en el Farol: dan la Theta frontal, una de las dos partes del índice, y su zumbido de "
            "red controla el contacto. En el Temari solo cuentan para los músculos tensos.",
            "No se pueden quitar.",
        ],
        [
            "Cz (centro)",
            "Reconoce los músculos tensos; registra el índice de implicación, que no entra en el premio.",
            "Se puede quitar.",
        ],
        [
            "AF7, AF8 (sobre los ojos)",
            "En el Farol hacen de centinelas de los parpadeos: sobre los ojos un parpadeo es mucho mayor que en Fz "
            "y FCz, donde podría pasar inadvertido y ensuciar la Theta. Reconocen también los músculos de la "
            "frente.",
            "Se pueden quitar: los juegos funcionan, pero en el Farol los parpadeos pequeños pueden pasar "
            "inadvertidos.",
        ],
        [
            "Giroscopio y acelerómetro de la placa",
            "Detienen el premio si la cabeza se mueve o la postura cambia.",
            "Están dentro de la placa: siempre están activos.",
        ],
        [
            "Banda cardíaca",
            "Solo en el juego Respiración, donde el casco no hace falta.",
            "La Respiración se hace solo con la luna, sin escucha y sin premio.",
        ],
    ], [3.6, 8.2, 4.8]),
    ("p", "Los electrodos que no se montan se marcan en la pantalla «El casco» con un clic más sobre el tipo de "
          "electrodo: después de «seco», «gel» y «copa de oro» viene «no montado», dibujado con un círculo "
          "discontinuo. Solo se puede hacer con Cz, AF7 y AF8, porque ningún juego depende solo de ellos. Un "
          "canal no montado no se enciende en la placa y no entra en las medidas; su interruptor en la placa debe "
          "girarse hacia los pines. La calibración del día solo vale con los mismos electrodos: si quitas uno, el "
          "juego pide una calibración nueva."),
    ("img", "04b_casco_lanterna_af8_tolto.png", "«El casco» para el Farol, con AF8 marcado como no montado (círculo discontinuo). En rojo las "
            "posiciones que encienden el farol."),
    ("h2", "Banda cardíaca"),
    ("p", "Sirve para el biofeedback de la Respiración. Sin banda la Respiración se puede hacer igualmente: la "
          "luna guía la respiración del mismo modo, pero sin escucha del latido y sin premio. El juego lee dos "
          "tipos de banda."),
    ("ul", [
        "**Bluetooth**: cualquier banda de pecho o sensor que transmita el latido con el servicio estándar "
        "Bluetooth «Heart Rate» (Bluetooth Low Energy). El juego se conecta solo a la primera que encuentra; "
        "antes hay que desconectar las demás apps o los teléfonos conectados a la banda.",
        "**ANT+**: las bandas que transmiten en ANT+, el sistema de radio que usan muchos aparatos deportivos, "
        "a través de una llave USB ANT+ (Garmin USB-m, Garmin USB2, CooSpo, CYCPLUS, Anself y similares). Con "
        "una llave que recibe bien llegan unos cuatro mensajes por segundo. Los intervalos reales entre un "
        "latido y el siguiente dependen de la banda, no de la conexión: las bandas que los miden los envían "
        "tanto por ANT+ como por Bluetooth. El soporte ANT+ se ha probado con una llave CooSpo (ANT USBStick2) "
        "y dos bandas, la Magene H303 y la Polar H10. La llave se prepara una sola vez (ver abajo).",
    ]),
    ("tab", [
        "Banda o sensor",
        "Conexión",
        "Estado",
        "Notas",
    ], [
        [
            "Magene H303",
            "Bluetooth y ANT+",
            "Probada en Bluetooth y en ANT+",
            "Envía el latido por minuto unas dos veces por segundo y saca de él los intervalos entre latidos, en "
            "las dos conexiones: la onda del latido sale mucho más pequeña de lo que es (ver abajo).",
        ],
        [
            "Polar H10",
            "Bluetooth y ANT+",
            "Probada en Bluetooth y en ANT+",
            "Envía los intervalos reales entre latidos, en las dos conexiones. Es la banda recomendada.",
        ],
        [
            "Polar H9, H7",
            "Bluetooth (H9 también ANT+)",
            "Deberían funcionar, no probadas",
            "",
        ],
        [
            "Garmin HRM-Dual, HRM-Pro",
            "Bluetooth y ANT+",
            "Deberían funcionar, no probadas",
            "",
        ],
        [
            "Wahoo TICKR, Coospo H6 y H808S",
            "Bluetooth y ANT+",
            "Deberían funcionar, no probadas",
            "",
        ],
        [
            "Brazaletes ópticos (Polar Verity Sense, Coospo HW807)",
            "Bluetooth",
            "Deberían funcionar, no probados",
            "Miden el latido con luz: algo menos precisos en la onda del latido.",
        ],
    ], [4.3, 3.6, 3.4, 5.3]),
    ("p", "«Deberían funcionar» es una deducción: estas bandas declaran el mismo servicio estándar que el juego "
          "lee, pero no se han probado con Ryōkan. Los relojes no están en la lista: incluso cuando transmiten el "
          "latido, lo miden con luz en la muñeca y lo actualizan despacio, y la onda del latido, que cambia en "
          "cada respiración, se pierde. Para este juego una banda de pecho da mejores resultados."),
    ("p", "**Magene H303 y Polar H10 comparadas.** Con la misma persona y la misma respiración guiada a 6 "
          "respiraciones por minuto, la onda del latido medida por el juego era de 17-28 latidos con la Polar H10 "
          "y de 3-7 con la Magene. La Magene envía un latido por minuto que es una media de varios latidos, y la "
          "media aplana la onda. La variabilidad latido a latido (RMSSD) era de 40-53 milisegundos con la H10 y "
          "de 14 con la Magene, un valor falso porque se calcula con intervalos sacados del latido por minuto: "
          "con la Magene la mitad de los intervalos era igual al anterior, con la H10 el 1%. Con la Magene el "
          "juego funciona, pero premia una onda más pequeña y menos precisa. Con la H10, Bluetooth y ANT+ se "
          "equivalen: en seis sesiones los intervalos recibidos cubrían todo el tiempo, sin latidos perdidos."),
    ("p", "**Preparar la llave ANT+** (una sola vez). En Windows la llave debe usar el controlador WinUSB: "
          "descarga el programa Zadig de [zadig.akeo.ie](https://zadig.akeo.ie/), conecta la llave, en Zadig "
          "elige *Options* → *List All Devices*, selecciona «ANT USBStick2» (o «ANT USB-m Stick»), elige el "
          "controlador WinUSB y pulsa *Install Driver* (o *Replace Driver*, si la llave ya tenía un controlador). "
          "Después de este paso Garmin Express ya no ve la llave; para volver atrás se desinstala el dispositivo "
          "desde el Administrador de dispositivos. En Linux hace falta permiso para usar la llave: se añade una "
          "regla udev con el comando de abajo y se vuelve a conectar la llave. En macOS no hace falta "
          "preparación."),
    ("nota", "echo 'SUBSYSTEM==\"usb\", ATTRS{idVendor}==\"0fcf\", ATTRS{idProduct}==\"1008\", MODE=\"0666\"' | sudo "
             "tee /etc/udev/rules.d/ant-usb.rules  (para la llave USB-m el código de producto es 1009)"),
    ("p", "**Si la llave recibe pocos latidos.** ANT+ transmite con poca potencia y siempre en la misma "
          "frecuencia, 2457 MHz, que está dentro de los canales 10, 11 y 12 del wifi de 2,4 GHz. Si el router usa "
          "uno de estos canales, la llave pierde la mayoría de los mensajes: en una prueba, con el wifi en el "
          "canal 11 llegaba el 15 %; en el canal 5, el 98 %. En Windows el canal se ve en las propiedades de la "
          "red wifi y se cambia en la configuración del router, eligiendo un canal entre 1 y 5. Si no, se usa la "
          "red de 5 GHz, si el router la tiene, o se apaga el wifi mientras se juega: el juego no necesita "
          "Internet. También ayuda tener la llave cerca de la banda, por ejemplo con un alargador USB. Cuando "
          "llega menos de un latido por segundo, la Respiración lo dice con un aviso."),
    ("h1", "3. Instalación: versiones portátiles"),
    ("p", "Es el camino más sencillo: dentro del paquete ya está todo, Python incluido. No se instala nada y no "
          "se toca el resto del ordenador. Los datos de las partidas van a **Documentos\\Ryokan\\dati** (la "
          "carpeta se crea en la primera partida); se puede elegir otra carpeta en los Ajustes."),
    ("h2", "Windows"),
    ("ol", [
        "Copia **Ryokan-1.3.0-windows.zip** donde prefieras, por ejemplo en Documentos.",
        "Clic derecho en el archivo → **Extraer todo…** → Extraer. Aparece la carpeta Ryokan-1.3.0-windows "
        "(unos miles de archivos: tarda unos minutos). No inicies el juego abriendo el zip con doble clic y "
        "haciendo clic dentro: Windows lo arrancaría desde una carpeta temporal sin las demás partes.",
        "Abre la carpeta y haz doble clic en **Ryokan.bat**. La primera vez Windows puede mostrar el aviso "
        "«Windows protegió su PC»: clic en *Más información* → *Ejecutar de todas formas*.",
        "Si la ventana no aparece, inicia **Ryokan (con messaggi).bat**: una ventana negra muestra el error. "
        "Los errores también se escriben en %APPDATA%\\Ryokan\\errori.log.",
    ]),
    ("h2", "Linux (x86_64)"),
    ("ol", [
        "Copia **Ryokan-1.3.0-linux-x86_64.run** en la carpeta personal.",
        "En un terminal: *sh Ryokan-1.3.0-linux-x86_64.run*. El paquete se extrae en ~/Ryokan-1.3.0 e inicia el "
        "juego. Con *--cartella CARPETA* se elige otra carpeta, con *--solo-estrai* se extrae sin iniciarlo.",
        "Las veces siguientes se inicia con **~/Ryokan-1.3.0/Ryokan.sh**.",
        "Para leer la placa hace falta permiso sobre el puerto serie: normalmente basta con añadirse al grupo "
        "dialout (*sudo usermod -aG dialout $USER*, luego cerrar la sesión y volver a entrar). El puerto de la "
        "placa suele llamarse /dev/ttyUSB0.",
    ]),
    ("h2", "macOS"),
    ("ol", [
        "Elige el zip de tu procesador: **Ryokan-1.3.0-macos-arm64.zip** para los Mac con chip Apple (M1 y "
        "posteriores), **Ryokan-1.3.0-macos-x86_64.zip** para los Mac con procesador Intel. Descomprímelo con "
        "doble clic.",
        "Ryōkan no está firmado por un desarrollador registrado en Apple, así que macOS lo bloquea la primera "
        "vez. Haz clic derecho en **Ryokan.app** → *Abrir*, y luego otra vez *Abrir*. En macOS 15 y "
        "posteriores: intenta abrirlo, cierra el aviso y luego en *Ajustes del Sistema* → *Privacidad y "
        "seguridad* pulsa *Abrir igualmente*.",
        "Si macOS dice que la aplicación está dañada, abre el Terminal y escribe *xattr -dr "
        "com.apple.quarantine* seguido de la ruta de la carpeta (se puede arrastrar la carpeta a la ventana del "
        "Terminal). El comando quita la marca «descargado de Internet».",
        "En la primera conexión de la banda macOS pide permiso para usar el Bluetooth: hay que concederlo. Si "
        "la aplicación no arranca, **Ryokan.command** abre el Terminal y muestra los mensajes. Las "
        "instrucciones están también en el archivo LEGGIMI-macOS.txt.",
    ]),
    ("h2", "Qué hay en la carpeta"),
    ("tab", [
        "En la carpeta",
        "Qué es",
    ], [
        [
            "Ryokan.bat, Ryokan.sh, Ryokan.app",
            "Inicia el juego (Windows, Linux, macOS)",
        ],
        [
            "Ryokan (con messaggi).bat, Ryokan.command",
            "Inicia el juego mostrando los posibles errores",
        ],
        [
            "python",
            "Python 3.13 autónomo con las bibliotecas (BrainFlow, pygame-ce, NumPy, Matplotlib, Bleak, pySerial, "
            "openant, pyusb)",
        ],
        [
            "ryokan",
            "El juego: código, textos en los cuatro idiomas, imágenes, sonidos, tipografías",
        ],
        [
            "Guida_Ryokan_IT.pdf y traducciones",
            "Esta guía en italiano, inglés, francés y español",
        ],
        [
            "LEGGIMI.md, README.md, LISEZMOI.md, LEAME.md",
            "Instrucciones breves en los cuatro idiomas",
        ],
        [
            "LICENSE.txt, LICENSE-CC-BY-NC-SA-4.0.txt, CREDITOS_ES.md",
            "Licencias y créditos de imágenes, sonidos, tipografías, bibliotecas",
        ],
    ], [6.4, 10.2]),
    ("p", "Para actualizar a una versión nueva basta con descomprimirla e iniciarla. Los ajustes se guardan en "
          "%APPDATA%\\Ryokan en Windows y en ~/.config/ryokan en Linux y macOS, los datos de las partidas en "
          "Documentos\\Ryokan\\dati: la versión nueva los encuentra, y la primera vez toma también los ajustes de una "
          "versión anterior que los guardaba junto al programa. Las opciones nuevas empiezan con el valor recomendado, "
          "y se mantienen las elecciones que habías cambiado."),
    ("h1", "4. Instalación: versión desde la línea de comandos"),
    ("p", "Para quien ya usa Python. Hace falta Python 3.10 o más reciente."),
    ("ol", [
        "Copia la carpeta Ryokan (la que contiene pyproject.toml) donde quieras.",
        "Abre un terminal (en Windows el Símbolo del sistema o PowerShell) y entra en la carpeta, por ejemplo "
        "*cd Documentos/Ryokan*.",
        "Instala con *python -m pip install .*: instala solo las bibliotecas que faltan.",
        "Inicia con *ryokan* o con *python -m ryokan*.",
    ]),
    ("p", "También se puede jugar sin instalar: desde la carpeta Ryokan basta *python -m ryokan*, si las "
          "bibliotecas ya están. Con *python -m ryokan --versione* se ve la versión. Como en las versiones portátiles, los ajustes "
          "están en %APPDATA%\\Ryokan en Windows y en ~/.config/ryokan en Linux y macOS; la variable de entorno "
          "RYOKAN_CONFIG permite indicar otra carpeta."),
    ("h1", "5. Primer inicio"),
    ("h2", "Idioma"),
    ("p", "Arriba a la derecha en la pantalla inicial: IT, EN, FR, ES (italiano, inglés, francés, español). En el "
          "primer inicio el juego está en inglés; el idioma elegido queda guardado."),
    ("h2", "Ventana, pantalla completa y resolución"),
    ("p", "El juego se abre en una ventana que ocupa casi toda la pantalla; la ventana se puede agrandar o "
          "reducir con el ratón. F11, o la opción «Pantalla completa» de los Ajustes, pasa a pantalla completa y "
          "vuelve, en cualquier momento: una medida en curso continúa."),
    ("p", "El diseño de referencia es el de un portátil de 1366×768. En pantallas distintas todo se amplía o se "
          "reduce en proporción, sin recortar nada, de 800×600 a 4K. En las pantallas pequeñas el texto queda más "
          "pequeño; en las grandes, ampliado, es un poco menos nítido que a su tamaño real."),
    ("h2", "Ajustes"),
    ("img", "02_impostazioni.png", "Los ajustes, con el modo desarrollador activado."),
    ("tab", [
        "Opción",
        "Qué hace",
        "Valor inicial",
    ], [
        [
            "Idioma",
            "Italiano, inglés, francés, español.",
            "inglés",
        ],
        [
            "Puerto de la placa",
            "El puerto serie de la Knight Board. Al lado aparecen los puertos encontrados: un clic los elige.",
            "COM5 (Windows), /dev/ttyUSB0",
        ],
        [
            "Carpeta de datos",
            "Dónde van partidas, calibraciones y progresos.",
            "Documentos\\Ryokan\\dati",
        ],
        [
            "Rondas por partida, minutos por ronda",
            "Duración de la partida. También se cambian en la pantalla que precede a la partida.",
            "3 de 2 minutos",
        ],
        [
            "Reposo inicial",
            "Segundos de reposo con los ojos abiertos al principio: sirven para elegir el umbral.",
            "60 s",
        ],
        [
            "Respiración (duración)",
            "Minutos de respiración guiada. También se cambia en la pantalla de la Respiración.",
            "10",
        ],
        [
            "Tarea mental",
            "La tarea sugerida en el Farol: palabras que empiezan por una letra, cosas de una categoría (animales, "
            "ciudades, oficios…) o contar hacia atrás de 3 en 3. En cada ronda, y cada minuto dentro de la ronda, "
            "el juego propone una letra, una categoría o un número de partida nuevos.",
            "palabras",
        ],
        [
            "Nivel",
            "Fácil, Normal o Difícil: cuánto mejor que en tu reposo tienes que hacerlo para obtener el premio "
            "(capítulo 6, «Cómo decide el juego el premio»).",
            "Normal",
        ],
        [
            "Red 50 Hz / 60 Hz",
            "La frecuencia de la corriente eléctrica de tu país: 50 Hz en Europa, África y gran parte de Asia, 60 "
            "Hz en Norteamérica, en parte de Sudamérica y de Japón. El control del contacto y el juego miden el "
            "zumbido a esta frecuencia; si el control del contacto ve el zumbido de la otra, lo dice.",
            "50 Hz",
        ],
        [
            "Música en los menús",
            "Música lenta (cítara guzheng y flauta xiao, compuesta y sintetizada por el programa) en las pantallas "
            "anteriores al juego. Se apaga sola durante el control del contacto, la calibración y los juegos.",
            "sí",
        ],
        [
            "Volumen, sonidos ambientales, sonido de la respiración",
            "El ambiente es bajo (campanillas o estanque según la estación; ninguno en invierno, porque en los "
            "juegos el viento es una señal) para no perturbar la medida.",
            "7, sí, sí",
        ],
        [
            "Modo desarrollador",
            "Muestra la repetición de grabaciones, la prueba de las tareas y la prueba de honestidad (capítulo 11).",
            "no",
        ],
        [
            "Pantalla completa",
            "Juego a pantalla completa.",
            "no",
        ],
    ], [4.0, 9.6, 3.0]),
    ("h2", "Quién juega"),
    ("p", "Cada persona tiene sus propios datos, sus calibraciones y sus progresos (pelotas bordadas, "
          "campanillas, minutos de respiración, mejor respiración). Elige un nombre de la lista o escribe uno "
          "nuevo y pulsa Crear."),
    ("h1", "6. El recorrido de una partida"),
    ("p", "Después de Jugar se elige el juego y de dónde viene la señal: con el casco NeuroPawn, o «Probar sin "
          "casco» (señal simulada, capítulo 11). Para la Respiración se elige entre «Con el casco», que graba "
          "también el EEG, pero solo para verlo después, y «Sin casco (solo banda)». Del casco a la calibración, "
          "las cuatro etapas de la preparación (Casco, Conexión, Contacto, Calibración) aparecen arriba a la "
          "derecha, con la actual resaltada."),
    ("img", "03_modalita.png", "La elección del juego y de la fuente de la señal."),
    ("h2", "1 · El casco"),
    ("p", "El esquema de la cabeza muestra las posiciones. Para cada una se indica el tipo de electrodo (seco, "
          "gel, copa de oro, y para Cz, AF7 y AF8 también «no montado»: un clic lo cambia) y en qué lado está la "
          "pinza de la oreja. Las elecciones quedan guardadas. Si cambias el tipo de electrodo respecto a la "
          "última vez, el juego aconseja la calibración completa."),
    ("h2", "2 · Conexión"),
    ("p", "El juego abre el puerto, hace hasta tres intentos y enciende los canales uno a uno. Tarda unos 20 "
          "segundos."),
    ("h2", "3 · Control del contacto"),
    ("p", "Antes de empezar conviene comprobar que cada cable esté en su entrada correcta de la placa y metido "
          "hasta el fondo: un cable en la entrada equivocada o metido a medias da zumbido en muchos electrodos a "
          "la vez."),
    ("p", "Diez segundos sin moverte, con los ojos abiertos. Luego suena el primer pitido, junto con el texto "
          "«Aprieta los dientes ahora» y una cuenta atrás: se aprietan enseguida los dientes y se mantienen "
          "apretados hasta el segundo pitido, tres segundos después. Al final un mapa de la cabeza marca cada "
          "electrodo: un círculo verde con ✓ si está bien, un anillo rojo con ✗ si hay que arreglarlo. Al lado, "
          "para cada electrodo que hay que arreglar, el juego dice qué falla y qué hacer. El botón «Detalles» "
          "muestra los números."),
    ("img", "05_contatto.png", "El control del contacto: en verde los electrodos que están bien, en rojo los que hay que arreglar, con "
            "lo que hay que hacer."),
    ("p", "Durante los diez segundos de quietud la pantalla muestra solo un punto y un anillo que se cierra "
          "despacio, para que no haya nada que leer. En el resultado solo cuentan los electrodos que necesita el "
          "juego elegido: para el Temari O1, O2 y Pz, para el Farol también Fz y FCz. Otro electrodo que haya que "
          "arreglar se marca con un anillo dorado, con una nota que dice que este juego no lo necesita, y no "
          "impide jugar."),
    ("tab", [
        "Control",
        "Bueno si",
        "Si falla",
    ], [
        [
            "Señal (amplitud en reposo)",
            "por debajo de 60 µV (150 µV para AF7 y AF8, que ven los parpadeos)",
            "«demasiado agitado»: contacto que se mueve o escaso",
        ],
        [
            "Zumbido de red (50 o 60 Hz)",
            "por debajo de 35 µV",
            "«zumbido eléctrico»: contacto débil, cable cerca de un enchufe. Si es alto en casi todos los "
            "electrodos a la vez la causa es común: ordenador enchufado a la red, pinza que apenas toca el lóbulo, "
            "cables poco metidos",
        ],
        [
            "Reacción a los dientes apretados",
            "la señal de los músculos crece al menos 3 veces (1,5 veces para O1 y O2, lejos de la mandíbula)",
            "«no nota los dientes»: el electrodo no toca la piel",
        ],
        [
            "Saturación",
            "nunca en el límite de la placa",
            "«saturado»: el electrodo no toca",
        ],
        [
            "Canales todos iguales",
            "los canales son distintos entre sí",
            "pinza de la oreja o referencia sueltas",
        ],
    ], [4.2, 5.6, 6.8]),
    ("p", "Se puede repetir el control o continuar igualmente: los tramos perturbados no se premian. Cada control "
          "guarda la señal en bruto y los resultados en la carpeta de datos, en «ryokan-contatto», así un control "
          "dudoso se puede revisar después."),
    ("h2", "4 · Calibración del día"),
    ("p", "Unos gestos guiados por los pitidos. El juego mide cuánto sube cada gesto la señal respecto al reposo "
          "y usa la mitad de la respuesta como umbral de la perturbación, dentro de límites seguros."),
    ("tab", [
        "Versión",
        "Gestos",
        "Cuándo conviene",
    ], [
        [
            "Breve (1 minuto aprox.)",
            "reposo, parpadeos, deglución (y dientes apretados si el control del contacto no los ha medido)",
            "normalmente: los demás umbrales vienen de la última completa",
        ],
        [
            "Completa (3 minutos aprox.)",
            "reposo, parpadeos, dientes, frente, deglución, cabeza girada, cabeza hacia delante, reposo final",
            "la primera vez, si la última completa tiene más de 14 días, si han cambiado los electrodos",
        ],
        [
            "Usar la de hoy",
            "ninguno",
            "si hoy ya has hecho una calibración con los mismos electrodos y no te has quitado el casco",
        ],
    ], [4.0, 7.0, 5.6]),
    ("p", "La calibración se comprueba sola, sin necesidad de leer números. Cada paso se juzga en cuanto termina:"),
    ("ul", [
        "**la quietud** es buena si como mucho una cuarta parte de los segundos tiene perturbaciones de "
        "músculos, de cabeza que se mueve o de ondas lentas en los electrodos alejados de los ojos (los "
        "parpadeos espontáneos no cuentan: con los ojos abiertos son normales);",
        "**un gesto** «se ve bien» si sube la señal lo bastante para poder calibrar su umbral y se reconocen al "
        "menos la mitad de las repeticiones; «se ve poco» si solo se reconocen algunas; «casi no se ve» si no "
        "se reconoce ninguna.",
    ]),
    ("p", "Si un paso no va bien, la pantalla dice por qué y cómo hacerlo mejor (por ejemplo «parpadea justo al "
          "oír el bip, cerrando bien los ojos»), y se elige entre repetirlo (tecla R) o seguir adelante "
          "(ESPACIO). Cada paso se puede intentar como máximo tres veces. Los intentos descartados se quedan en "
          "el archivo en bruto, señalados con el marcador 98, pero no entran en el cálculo. Si un gesto no se ve, "
          "para esa perturbación el juego usa los valores de partida, que sirven casi siempre; si la quietud "
          "sigue agitada, no se calibra ningún umbral, porque con una referencia agitada los umbrales saldrían "
          "demasiado sensibles."),
    ("img", "06_taratura_esito.png", "Un paso que hay que rehacer: qué falla, cómo rehacerlo, y la elección entre repetir y seguir adelante."),
    ("p", "Al final un resumen con ✓ (bien), ! (a tener en cuenta) y ✗ (no logrado) dice si se puede jugar, qué "
          "hará el juego con cada perturbación y qué electrodos revisar. Los gestos bien reconocidos están en una "
          "sola línea. Un gesto puede también verse bien pero ser mucho más débil, o más fuerte, que en las "
          "calibraciones anteriores: su línea lo dice con un «!». La calibración vale igualmente; un gesto más "
          "débil de lo habitual a menudo quiere decir que un electrodo toca peor de lo habitual, y conviene "
          "revisarlo. Si conviene rehacerla aparece el botón «Rehacer la calibración»."),
    ("img", "07_taratura_riassunto.png", "El resumen de la calibración: aquí la deglución no se ha visto y el juego usa para esa perturbación "
            "los valores de partida."),
    ("h2", "5 · La partida"),
    ("ul", [
        "**Reposo** (60 segundos): ojos abiertos, mirada suave sobre el paisaje. Los primeros 30 segundos "
        "sirven para conocer tu señal en calma, el resto para elegir el umbral. Si hay demasiadas "
        "perturbaciones el reposo se alarga 30 segundos.",
        "**Solo en el Farol, 30 segundos de prueba de la tarea.** Primero un recuadro muestra la tarea; cuando "
        "pulsas ESPACIO el recuadro desaparece y queda solo la escena, porque leer durante la medida haría "
        "mover los ojos. Al final el juego dice si tu índice de concentración ha subido con claridad (al menos "
        "0,3 desviaciones estándar por encima del reposo), poco, o si las perturbaciones no han permitido "
        "saberlo, y usa la respuesta para actualizar los pesos del índice (capítulo 8).",
        "**Ronda**: el juego responde a la mente. Arriba queda solo «Ronda 1/3», así la mirada no tiene nada "
        "que leer. En el Farol la indicación de la tarea (la letra, la categoría o el número de partida) está "
        "escrita, tenue, en el papel del farol; cada minuto cambia, con un sonido suave, y durante unos "
        "segundos se ve más marcada. El número y la duración de las rondas se eligen en la pantalla que precede "
        "a la partida, con los botones de abajo; se recomiendan 3 rondas de 2 minutos.",
        "**Pausa** entre las rondas: primero el juego te hace ver de nuevo lo que la ronda ha ganado, las "
        "puntadas bordadas una a una en la pelota grande (Temari) o las campanillas que se vuelven a encender "
        "una tras otra (Farol), cada una con su nota; ESPACIO salta. Luego se respira, uno se estira, y ESPACIO "
        "continúa. La pausa dice cuánto ha subido el Alfa (Temari) o el índice de concentración (Farol) "
        "respecto al reposo, cuánto tiempo se ha perdido por perturbaciones y sobre todo por cuál.",
        "**Fin**: un poema de Ryōkan y una estampa de Hiroshige de la estación, los resultados, un recuadro "
        "«Qué significa» y el informe.",
    ]),
    ("img", "12_temari_pausa.png", "La pausa entre rondas del Temari: las puntadas bordadas en la ronda reaparecen una a una en la pelota "
            "grande, cada una con su nota."),
    ("p", "Esc detiene la partida y pregunta qué hacer: S guarda lo que hay, X lo descarta, otra tecla continúa. "
          "Mientras la pregunta está abierta el tiempo de la ronda no corre. Después de X, durante 6 segundos un "
          "aviso permite cambiar de idea: Z guarda la partida de todos modos. **Señal interrumpida.** Si la placa "
          "no envía datos durante 4 segundos (cable desconectado, batería agotada, conexión perdida), la partida "
          "se detiene sola y dice qué comprobar; R vuelve a conectar la placa, y cuando vuelven los datos la "
          "ronda sigue donde estaba. El tiempo sin señal no cuenta, y el archivo de la partida registra las "
          "interrupciones."),
    ("h2", "Cómo decide el juego el premio"),
    ("p", "El umbral, es decir, el nivel que la medida debe superar para obtener el premio, parte de tu reposo. "
          "El juego guarda todos los valores del reposo y los ordena: en el nivel Normal, en la primera ronda el "
          "umbral es más alto que el 55% de los momentos del reposo, en la segunda que el 62%, en la tercera y "
          "las siguientes que el 70%. Así el premio llega solo cuando lo haces mejor que en tu reposo, y un poco "
          "mejor en cada ronda."),
    ("tab", [
        "Nivel",
        "Ronda 1",
        "Ronda 2",
        "Ronda 3 y siguientes",
    ], [
        [
            "Fácil",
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
            "Difícil",
            "62%",
            "70%",
            "80%",
        ],
    ], [2.6, 2.2, 2.2, 3.2]),
    ("p", "Durante una ronda el umbral solo puede subir: cada 10 segundos el juego mira los últimos 30 y, si el "
          "premio ha llegado mucho más a menudo que el objetivo (más o menos la mitad del tiempo en el Temari, "
          "dos tercios en el Farol), lo sube un poco. Nunca baja del nivel de partida de la ronda, y si al final "
          "de una ronda está más alto que el nivel de la siguiente, la ronda siguiente empieza desde ahí. Los "
          "momentos en que una señal de somnolencia detiene el premio no cuentan en este cálculo. Si el premio "
          "llega casi siempre o casi nunca, al final el juego sugiere cambiar de nivel."),
    ("p", "Los umbrales son decisiones de diseño, no valores tomados de un estudio: sirven para que el premio "
          "señale un cambio respecto al reposo de ese día, y no un estado que ya estaba."),
    ("p", "El premio no sigue cada instante: el juego mira la media de los últimos 3 segundos de señal limpia, "
          "porque de un instante a otro el EEG cambia casi al azar. Por eso la pelota y el farol responden con "
          "unos segundos de retraso: cuando pruebes algo, espera 3-5 segundos antes de juzgar su efecto. La "
          "pelota se colorea y vuelve a ser gris, y la luz crece y baja, a la misma velocidad: siguen encendidas "
          "solo mientras la señal sigue por encima del umbral."),
    ("p", "Antes y después de la partida el juego pide un número del 0 al 10: en Temari cuánta calma sientes, en "
          "el Farol qué tan fácil te resulta concentrarte. Se puede saltar. Al final los dos números aparecen en "
          "los resultados y quedan en los datos, así que con el tiempo puedes ver si las partidas con más premio "
          "son también aquellas en las que te sientes mejor."),
    ("h1", "7. Los tres juegos"),
    ("h2", "Temari (quietud)"),
    ("p", "El temari es una pelota bordada a mano, un juguete tradicional japonés: se enrolla un hilo alrededor "
          "de un núcleo blando y encima se bordan dibujos de colores. Delante de la cabaña, la pelota de Ryōkan "
          "se queda quieta sobre el prado, con el centro a la altura del horizonte, donde la mirada se posa "
          "recta, y se llena de color cuando el Alfa de la nuca (media de O1, O2, Pz) supera el umbral; cuando "
          "falta el premio vuelve a ser gris. No se mueve nunca y su color cambia lentamente y de modo uniforme, "
          "porque seguir un objeto con los ojos y los efectos visuales vivos bajan precisamente el Alfa de la "
          "nuca y molestan a los electrodos. El paisaje hace de espejo de la mente, con movimientos lentos y "
          "pequeños: cuando el Alfa está lejos del umbral cae más nieve (pétalos u hojas, según la estación) y el "
          "árbol se mece un poco; cuando la mente se calma la nieve se aclara y el árbol se queda quieto. La "
          "señal principal es el sonido: el viento sopla fuerte con la mente agitada y calla con la mente "
          "tranquila, y mientras la pelota está en color suena un cuenco tibetano, así el juego se puede seguir "
          "sin mirar. El viento sigue el mayor entre el color de la pelota y la cercanía de la medida al umbral, "
          "con unos segundos de retraso; durante el reposo inicial y las pausas se queda a medias, siempre igual, "
          "para no cambiar la medida de referencia."),
    ("p", "Si la Theta de la nuca crece respecto al Alfa más de lo que lo hacía en el reposo, el premio se "
          "detiene: una relación Theta/Alfa que sube es señal de somnolencia o de mente que divaga (Braboszcz y "
          "Delorme, 2011). La relación, y no la Theta sola, distingue la quietud de la somnolencia, porque en la "
          "meditación a menudo crecen juntos el Alfa y la Theta (Lomas et al., 2015). Juega con los ojos "
          "abiertos: cerrarlos sube mucho el Alfa y daría el premio sin ningún cambio de la mente (capítulo 8)."),
    ("p", "Cada 20 segundos en color, sumados entre partidas, añaden una puntada al crisantemo bordado. Con 48 "
          "puntadas la pelota está terminada, entra en la colección y se empieza otra con otros colores. Durante "
          "la ronda anochece despacio sobre el paisaje."),
    ("img", "11_temari_ripresa.png", "Temari: la pelota en color delante de la cabaña; arriba solo el número de la ronda."),
    ("p", "Las bandas son personales: en los primeros 30 segundos de reposo el juego busca tu pico Alfa (la "
          "frecuencia a la que tu Alfa es más fuerte, normalmente entre 8 y 12 oscilaciones por segundo) y "
          "desplaza el Alfa y la Theta alrededor de ese pico. Si el pico no se ve con claridad se quedan las "
          "bandas 8-12 y 4-7 Hz. El informe dice qué pico se ha encontrado."),
    ("p", "Al final el recuadro «Qué significa» explica cuánto ha subido tu Alfa respecto al reposo en cada ronda "
          "(en porcentaje), si ha crecido de una ronda a otra, cuánto tiempo se ha perdido por perturbaciones y "
          "cómo ha ido respecto a la partida anterior."),
    ("img", "13_temari_fine.png", "El final del Temari: las pelotas de la colección, el poema y el recuadro «Qué significa»."),
    ("p", "**Cómo ayudar a la pelota:** no empujarla. Mirada suave, mandíbula y hombros sueltos, respiración "
          "lenta; si llega un pensamiento, dejarlo pasar."),
    ("h2", "Farol (concentración)"),
    ("p", "Ha caído la tarde. En el centro de la pantalla hay un farol de papel que no se mueve nunca, así los "
          "ojos pueden quedarse quietos o entornados. Mientras la concentración se sostiene la llama sube y el "
          "halo se ensancha; cuando baja, la luz se recoge, en pocos segundos. Cada segundo de buena luz calienta "
          "el color del papel y ensancha el charco de luz en el suelo, que no retrocede. Cada 15 segundos de "
          "buena luz suena una campanilla, cada vez una nota más aguda de la escala pentatónica, y se enciende "
          "una de las cinco campanillas colgadas bajo el farol. Las campanillas permiten seguir el juego también "
          "con los ojos entornados."),
    ("p", "Concentrarse, aquí, quiere decir mantener viva una tarea mental silenciosa. El juego sugiere una "
          "(palabras con una letra, cosas de una categoría, números hacia atrás), pero también vale una tarea "
          "propia. El juego la mide con un índice de concentración hecho de dos señales, el Alfa de la nuca y la "
          "Theta de la frente, comparadas con tu reposo sin tarea, más un freno para la somnolencia. Al principio "
          "las dos partes pesan lo mismo. En cada prueba de la tarea, y con la prueba de las tareas, el juego "
          "mira cuál de las dos responde más en ti, el Alfa que baja o la Theta que sube, y le da un poco más de "
          "peso, porque las medidas que siguen mejor la atención cambian de una persona a otra (Fahimi et al., "
          "2017). Las pruebas se suman de partida en partida, así que los pesos se mueven despacio, y ninguna de "
          "las dos partes baja de un quinto. Una prueba con señales de somnolencia no cuenta. Los pesos usados se "
          "escriben en el recuadro final."),
    ("p", "**El Alfa de la nuca** (O1, O2, Pz) suele bajar cuando la mente trabaja con palabras y significados, "
          "y sube con la calma y la relajación; con algunas tareas dirigidas hacia dentro, como el cálculo "
          "mental, puede en cambio subir, y por eso el juego aconseja palabras o categorías. **La Theta de la "
          "frente** (Fz, FCz) crece con el esfuerzo mental y con la memoria de trabajo, pero no en todas las "
          "personas de forma clara. **La Theta de la nuca** sube con la somnolencia y con los pensamientos que "
          "divagan: el juego solo cuenta la Theta que sube más delante que detrás, y si la de la nuca supera tu "
          "reposo en una desviación estándar el farol baja casi hasta una brasa. El índice de implicación y los "
          "parpadeos van a los datos pero no deciden el premio. Las razones de estas decisiones, con los "
          "estudios en que se basan, están en el capítulo 8."),
    ("p", "Fz es el electrodo con el contacto más frágil, y un contacto que empeora sube las ondas lentas y "
          "podría encender el farol por motivos técnicos. Por eso el juego controla el zumbido de red en Fz y "
          "FCz: si sube más de 4 veces respecto al reposo, el premio se suspende."),
    ("p", "Los parpadeos y los movimientos de los ojos perturban precisamente Fz y FCz: en esos momentos el farol "
          "no recibe premio. Para reconocerlos el juego mira también AF7 y AF8, sobre los ojos, donde un parpadeo "
          "es mucho mayor. Quien parpadea a menudo verá el farol en pausa durante parte del tiempo; el umbral "
          "solo se adapta en los tramos limpios, así que las pausas no hacen el juego más fácil ni más difícil."),
    ("img", "11_lanterna_ripresa.png", "Farol: la llama alta, la indicación de la tarea escrita en el papel, el charco de luz y las "
            "campanillas bajo el farol."),
    ("p", "Al final el recuadro «Qué significa» explica cuánto ha subido el índice del Farol respecto al reposo, "
          "qué ha hecho el Alfa de la nuca, durante cuánto tiempo hubo somnolencia y cómo fue la prueba de la "
          "tarea."),
    ("img", "13_lanterna_fine.png", "El final del Farol, con el recuadro «Qué significa»."),
    ("p", "**Cómo mantener encendido el farol:** sigue en la tarea aunque no lleguen las palabras: buscar con "
          "calma cuenta tanto como encontrar. El esfuerzo de los músculos no ayuda: si aprietas los dientes o la "
          "frente se levanta una ráfaga de viento, la llama vacila y el premio se detiene. Concentrarse no es "
          "apretar."),
    ("h2", "Respiración"),
    ("p", "La Respiración es un biofeedback del latido y ayuda a calmarse con la respiración, por ejemplo cuando "
          "la ansiedad acelera el corazón. Se respira siguiendo la luna: se abre al inspirar, se cierra al "
          "espirar. Se puede hacer también con los ojos cerrados: el sonido sigue a la luna, sea cual sea la "
          "duración de las fases: un acorde claro que crece mientras la luna se abre y uno más grave que baja "
          "mientras se cierra, así que se oye cuándo cambiar de fase y cuánto dura cada una. Los dos sonidos se "
          "apagan con la opción «Sonido de la respiración» de los Ajustes. La duración se elige en la pantalla de "
          "la Respiración: se recomiendan 10 minutos."),
    ("p", "**La onda del latido.** El corazón no late como un metrónomo. Cuando inspiras se acelera un poco, "
          "cuando espiras se frena: por ejemplo pasa de 60 a 70 latidos por minuto y vuelve a 60, en cada "
          "respiración. La diferencia, aquí 10, es la onda del latido (en medicina se llama arritmia sinusal "
          "respiratoria, y es normal y sana). La produce sobre todo el nervio vago, una especie de freno del "
          "corazón que se suelta al inspirar y se aprieta al espirar; su amplitud depende también, sin embargo, "
          "de lo lenta y profunda que es la respiración (capítulo 8). Respirando despacio, en "
          "torno a 6 respiraciones por minuto, la respiración, el latido y los reflejos de la presión arterial se "
          "mueven juntos y la onda se hace lo más amplia posible: se llama resonancia (Lehrer y Gevirtz, 2014). "
          "El latido sigue a la respiración con un pequeño retraso, que se nota más a ritmos lentos: la curva "
          "roja y la luna no coinciden del todo, y es normal."),
    ("p", "Con la banda la partida empieza con una **escucha** de dos minutos respirando libremente: la luna está "
          "quieta y se respira como venga. Luego la luna guía la respiración y en cada respiración el juego mide "
          "la onda, es decir, la diferencia entre el latido más alto y el más bajo de esa respiración. El premio "
          "llega en cada respiración en la que la onda es al menos tan amplia como tu **onda habitual** y sigue "
          "la respiración con regularidad: el latido sube y baja junto con la luna, sin sacudidas. La onda "
          "habitual es la mediana de tus últimas cinco sesiones; los días en que la onda es más pequeña de lo "
          "habitual, el premio va a las mejores respiraciones de la sesión, las que superan la mediana de las "
          "doce últimas, y al final el juego lo dice; la primera vez el juego la mide en las seis primeras "
          "respiraciones después de que la luna termina de frenar, y hasta entonces no da premios. Con el premio "
          "la luna se rodea de un halo dorado. Dentro de la luna una frase dice en cada respiración cómo va: la "
          "onda de la respiración que acaba de terminar, cuánta hacía falta y un consejo si no bastaba (espirar "
          "despacio y hasta el fondo, seguir la luna)."),
    ("p", "**El panel.** Abajo a la izquierda, las barras de la onda de las últimas respiraciones, con el número "
          "de la última; arriba a la derecha la onda que da el premio y el latido; debajo, la curva roja del "
          "latido sobre la curva discontinua de la respiración guiada. Si de la banda llegan muy pocos latidos, "
          "un aviso arriba a la izquierda dice que la onda no se puede medir bien y qué hacer. Con una banda que "
          "envía los intervalos reales entre latidos, como la Polar H10, el juego calcula el latido a partir de "
          "cada uno de ellos; si no, usa el latido por minuto de la banda, promediado sobre varios latidos, que "
          "aplana la onda."),
    ("p", "**El paisaje y la recuperación.** El paisaje sigue tu latido, como un espejo. Cuando el latido medio "
          "de la última respiración está por encima de tu latido de reposo se levanta el viento y el estanque "
          "bajo la luna se riza; cuando baja, el viento amaina y el estanque vuelve a quedar liso. Cuando el "
          "latido llega a un nuevo mínimo, o vuelve a bajar después de una subida, se enciende una luciérnaga, "
          "con una nota suave. Si al principio el latido está alto, al menos 5 por encima de tu reposo, y luego "
          "vuelve a él, suena la campana y aparece una estrella: es la recuperación, y al final el juego dice "
          "cuánto tardaste. El juego calcula solo tu latido de reposo: es el valor central (la mediana) de las escuchas de las diez últimas sesiones en las que marcaste poca agitación (de 0 a 3). Hacen falta al menos tres; antes usa el minuto más bajo de las cinco últimas sesiones, y antes aún la escucha de la propia sesión. El valor se actualiza solo: si tus escuchas tranquilas cambian, la línea las sigue al cabo de unas sesiones, mientras que un solo día raro no la mueve. Las luciérnagas verdes, en cambio, se comparan con la escucha de ese día, así que incluso en un día agitado se ve cuándo el latido vuelve a bajar. Antes y después de la sesión el juego pregunta cuánta agitación sientes, de 0 a "
          "10: es el resultado que más cuenta, porque en una sesión la agitación cambia más que el latido. Con "
          "«Libre: encuentra tu manera» la luna se queda quieta y nadie guía la respiración: solo está el "
          "paisaje, y eres tú quien descubre qué te calma. Al final un gráfico muestra el latido de la sesión, la "
          "línea de tu reposo, las luciérnagas y la estrella, si la hubo."),
    ("p", '**Con el casco.** Si en la Respiración llevas también el casco, antes de la sesión se hace la calibración del día y durante el juego el EEG solo se graba. El informe completo muestra entonces, bajo el latido, las ondas de la nuca y de la frente (Delta, Theta, Alfa, Beta) cada 30 segundos respecto a la escucha, con en gris los momentos con perturbaciones, y algunas medidas: el Alfa de la nuca y su frecuencia, la Theta de la frente, la relación Theta/Alfa como señal de somnolencia y, cuando guía la luna, la diferencia del Alfa entre espiración e inspiración. Los estudios sobre la respiración lenta no coinciden (en algunos el Alfa sube, en otros baja): el informe solo compara la sesión con su escucha y no da juicios.'),
    ("p", "**Cómo leer el paisaje.** La referencia es tu latido de reposo, o la escucha mientras el reposo no se "
          "conoce. El viento casi no se oye cuando tu latido está en tu referencia o por debajo, y crece un poco "
          "por cada latido por minuto de más, hasta el máximo a 12 latidos por encima; el estanque hace lo "
          "contrario. El viento se ve también en los juncos de la orilla, que se doblan y se mecen. El paisaje "
          "usa el latido medio de la última respiración, es decir de los últimos 10 segundos, porque el latido "
          "sube con cada inspiración y baja con cada espiración: cuando pruebes algo (soltar los hombros, espirar "
          "más largo, dejar ir un pensamiento) espera 10-20 segundos antes de mirar su efecto. La curva roja del "
          "panel de abajo muestra en cambio el latido instante a instante. Las luciérnagas son de dos colores. "
          "Una luciérnaga amarilla se enciende cuando el latido baja del valor más bajo de los últimos 3 minutos, "
          "así que pueden llegar también con la sesión avanzada. Una luciérnaga verde, con una nota un poco más "
          "grave, se enciende cuando el latido, después de una subida, vuelve a bajar al menos 7 latidos y queda "
          "al menos 3 por debajo del latido de la escucha de esa sesión; llega como mucho una por minuto. Cuando "
          "el latido se queda en reposo, es decir en la línea discontinua del gráfico final o como mucho un "
          "latido por encima, cada 20 segundos seguidos se enciende una pequeña estrella en el cielo, con el "
          "sonido de una campana lejana; las salidas de menos de 5 segundos no interrumpen la cuenta, y las "
          "estrellas quedan encendidas hasta el final. Respira de forma cómoda: si aguantas la respiración el "
          "latido baja unos segundos y vuelve a subir cuando respiras, y lo que cuenta es dónde se queda en "
          "conjunto. Las luciérnagas empiezan después de los primeros 45 segundos y aparecen con al menos 12 "
          "segundos de distancia. Una respiración muy profunda sube el latido mientras inspiras: el viento puede "
          "crecer unos segundos aunque te estés calmando."),
    ("p", "**La búsqueda de la respiración.** La luna empieza un poco más rápida que la respiración de todos los "
          "días (la primera vez a 9 respiraciones por minuto) y baja despacio. Luego busca la respiración que te "
          "da la onda más amplia: prueba respiraciones cercanas a la mejor conocida, cambiando el ritmo (entre "
          "4,5 y 7,5 respiraciones por minuto, media respiración cada vez) o la proporción entre inspiración y "
          "espiración (de iguales hasta una espiración el doble de larga)."),
    ("p", "Cada prueba dura unos 40 segundos y se coloca entre dos tramos de la respiración de referencia, la "
          "mejor conocida. La onda de cada tramo se mide en sus últimos 30 segundos, porque el corazón tarda "
          "algunas respiraciones en adaptarse. La ganancia de una prueba es su onda menos la media de las dos "
          "referencias de al lado. Una prueba gana si amplía la onda al menos 4 latidos, y solo se convierte en "
          "la nueva referencia si gana una segunda vez, en la misma sesión o en una de las siguientes, con una "
          "ganancia media de al menos 2 latidos. La onda de una misma respiración varía mucho de un tramo a otro, "
          "y una respiración más lenta da al latido más tiempo para subir y bajar: con una sola victoria la "
          "búsqueda seguiría al azar y se deslizaría hacia la respiración más lenta. Si durante una prueba el "
          "latido medio sube 4 latidos por encima de la referencia, la prueba se interrumpe: esa respiración era "
          "cansada. Las pruebas se hacen solo en los primeros minutos de la sesión, 4 como mucho y no más de la "
          "mitad; después la luna mantiene la mejor respiración hasta el final, para que el latido tenga tiempo "
          "de asentarse, y la frase dentro de la luna lo dice. Cuando la mejor respiración se mantiene igual "
          "durante dos sesiones seguidas, la luna hace como mucho una prueba por sesión. El juego recuerda la "
          "mejor respiración, las pruebas hechas y las que quedan por confirmar, y la vez siguiente empieza desde "
          "ahí."),
    ("p", "**Por qué una búsqueda personal, y por qué el premio sigue a la onda.** Cada persona tiene su ritmo "
          "de resonancia, en los adultos normalmente entre 4,5 y 6,5 respiraciones por minuto (Shaffer y Meehan, "
          "2020); la forma de buscarlo, con referencias y pruebas alternas, es una elección de este juego. La "
          "onda responde a cada respiración, así que el premio llega enseguida cuando la respiración funciona; "
          "el latido medio, en cambio, cambia poco en una sesión (Shao et al., 2024), y por eso el juego no lo "
          "usa como premio. Las razones, con los estudios, están en el capítulo 8."),
    ("img", "21_respiro_onda.png", "Respiración: dentro de la luna el comentario sobre la respiración que acaba de terminar, el halo "
            "dorado del premio, el latido (rojo) y las barras de la onda de cada respiración."),
    ("p", "Al final los números dicen cuántos minutos has respirado con la luna, el latido en la escucha y en el "
          "último minuto, cuántos latidos subió y bajó de media en cada respiración (al lado, cuánto normalmente) "
          "y cuántas luciérnagas se encendieron, la agitación antes y después y, si la hubo, el tiempo de "
          "recuperación; a la derecha un gráfico muestra el latido de la sesión. El recuadro «Qué significa» los "
          "explica: si el latido bajó, cómo había cambiado en las sesiones anteriores, si la onda fue más o menos "
          "amplia de lo habitual, cuántas respiraciones tuvieron premio, qué respiraciones se probaron y cuál es "
          "la mejor hasta ahora. Si de la banda llegaron muy pocos latidos, el recuadro empieza diciéndolo."),
    ("img", "22_respiro_fine.png", "El final de la Respiración con el recuadro «Qué significa»."),
    ("nota", "Respirar por la nariz sin forzar. Si hay mareo, volver a respirar libremente. La Respiración no "
             "sustituye los fármacos ni los tratamientos para el corazón: si el latido es muy rápido sin motivo, con "
             "dolor en el pecho, falta de aire o desmayos, hace falta un médico."),
    ("h1", "8. Las bases científicas de los juegos"),
    ("p", "Este capítulo explica, juego por juego, qué mide Ryōkan, por qué ha elegido precisamente esa medida, "
          "qué dicen de ella los estudios y qué partes son en cambio decisiones tomadas para este juego. Los "
          "párrafos que empiezan con «Qué dicen los estudios» recogen resultados publicados, con el autor y el "
          "año; los que empiezan con «Decisiones de diseño» describen reglas y números decididos para el juego, "
          "que ningún estudio ha puesto a prueba. Las referencias completas están al final de la guía, en "
          "«Ejemplos de bibliografía de referencia»."),
    ("h2", "Qué mide el juego y qué no puede decir"),
    ("p", "Ryōkan registra dos señales: la actividad eléctrica del cerebro recogida por los electrodos del casco "
          "(EEG) y el latido del corazón transmitido por la banda. A partir de estas señales calcula unos pocos "
          "números y los compara, momento a momento, con los del reposo al principio de la misma partida. El "
          "premio solo dice que un número se ha desplazado en la dirección buscada respecto a ese reposo. No "
          "dice que estés meditando, que te concentres en sentido absoluto ni que el cerebro y el corazón estén "
          "bien. Ryōkan no es un dispositivo médico: no diagnostica, no cura, y sus números no se pueden comparar "
          "con los de un EEG o un electrocardiograma clínicos, ni con los de otra persona."),
    ("p", "El neurofeedback se basa en el aprendizaje por refuerzo: si un estado del cerebro se premia enseguida, "
          "con el tiempo resulta más fácil volver a encontrarlo (Sitaram et al., 2017). Que este aprendizaje "
          "traiga beneficios fuera de la sesión es en cambio objeto de debate. En muchos estudios quien recibe "
          "un premio falso, que no sigue a su propio cerebro, mejora casi tanto como quien recibe el verdadero, y "
          "una parte del efecto parece venir de las expectativas, de la motivación y del hecho mismo de "
          "detenerse en silencio (Thibault y Raz, 2017). Por eso un grupo amplio de especialistas pide que los "
          "estudios comparen el premio verdadero con uno falso y describan con precisión qué han medido (Ros et "
          "al., 2020). Ryōkan no se ha probado en un estudio de este tipo; la prueba de honestidad del modo "
          "desarrollador (capítulo 11) permite sin embargo a cada cual un pequeño control del mismo tipo sobre "
          "sus propias partidas."),
    ("h2", "La señal EEG y cómo la limpia el juego"),
    ("p", "El EEG está hecho de oscilaciones superpuestas. Se describen por su frecuencia, es decir, cuántas "
          "veces oscilan en un segundo (hercios, Hz), y se agrupan en bandas: la Theta entre 4 y 8 Hz, el Alfa "
          "entre 8 y 12 Hz, la Beta por encima de 13 Hz. La potencia de una banda dice cuánta fuerza tiene esa "
          "oscilación en un tramo de señal. Cada cuarto de segundo el juego calcula la potencia de las bandas "
          "sobre el último segundo de señal y la expresa en escala logarítmica, así que una duplicación cuenta "
          "igual cuando la onda es débil y cuando es fuerte."),
    ("p", "**Bandas personales.** La frecuencia a la que el Alfa es más fuerte, el pico Alfa, cambia de una "
          "persona a otra, normalmente entre 8 y 12 Hz, y cambia también con la edad. Por eso Klimesch (1999) "
          "propone no usar bandas fijas sino construirlas alrededor del pico de cada persona. En los primeros 30 "
          "segundos del reposo el juego busca el pico en O1, O2 y Pz después de quitar la tendencia de fondo del "
          "espectro, es decir, la caída regular de la potencia del EEG al aumentar la frecuencia, como proponen "
          "Donoghue et al. (2020), y solo lo acepta si sobresale con claridad. A partir de ahí el Alfa va de 2 Hz "
          "por debajo del pico a 2 Hz por encima, la Theta de la nuca de 6 a 3 Hz por debajo del pico (no por "
          "debajo de 3,5 Hz) y la Theta de la frente de 4 Hz a 2 Hz por debajo del pico (como máximo 8 Hz). Sin "
          "un pico claro se quedan las bandas 8-12, 4-7 y 4-8 Hz. El principio viene de la bibliografía; los "
          "límites precisos de las bandas son una adaptación elegida para el juego."),
    ("p", "**La comparación con el reposo.** Aparecen a menudo dos herramientas estadísticas. La desviación "
          "estándar mide cuánto se alejan normalmente los valores del reposo de su media; la puntuación z dice "
          "cuántas desviaciones estándar está un valor por encima o por debajo de la media del reposo, y permite "
          "sumar medidas distintas en la misma escala. Un cuantil es el valor por debajo del cual cae una "
          "determinada parte de los momentos del reposo: el cuantil 0,70 es más alto que el 70% de esos "
          "momentos. La referencia es siempre el reposo de la misma partida, con los ojos abiertos, porque la "
          "señal cambia de un día a otro y de una persona a otra más de lo que cambia con el estado de la "
          "mente."),
    ("p", "**Los artefactos.** Mucho de lo que llega a los electrodos no viene del cerebro. Los parpadeos y los "
          "movimientos de los ojos producen ondas lentas, entre 0,5 y 6 Hz, que caen justo en la banda Theta; "
          "los músculos de la mandíbula y de la frente producen actividad rápida, aquí medida entre 25 y 45 Hz; "
          "la cabeza que se mueve desplaza los electrodos sobre la piel. El juego reconoce estas perturbaciones "
          "con los umbrales de la calibración del día (la mitad de la respuesta de cada gesto), con el giroscopio "
          "y el acelerómetro de la placa y con el límite de saturación, y en los cuartos de segundo perturbados "
          "no mide ni premia. En el Farol las precauciones son mayores, porque un parpadeo en Fz y FCz podría "
          "parecer Theta: AF7 y AF8, sobre los ojos, hacen de centinelas, y si el zumbido de red en Fz o FCz "
          "crece más de 4 veces respecto al reposo, señal de que el contacto empeora, el premio se suspende."),
    ("p", "**Qué permite la placa.** La Knight Board usa electrodos secos y una sola referencia, la pinza en el "
          "lóbulo. Sin gel el contacto con la piel es menos estable y la señal es más ruidosa que la de un EEG de "
          "laboratorio. El juego lo tiene en cuenta comparando cada medida con el reposo de la misma partida en "
          "lugar de con valores publicados, que con esta placa no valdrían."),
    ("p", "**Decisiones de diseño: media de 3 segundos y umbrales que suben.** De un segundo a otro la potencia "
          "estimada sobre una ventana breve cambia casi al azar, y un premio que siguiera cada instante se "
          "encendería y se apagaría sin parar. Por eso el premio mira la media de los últimos 3 segundos de señal "
          "limpia, y después de una perturbación solo vuelve a empezar cuando al menos la mitad de esos 3 "
          "segundos está limpia; a cambio, la respuesta llega con unos segundos de retraso. Los umbrales siguen "
          "el principio del refuerzo gradual descrito para el neurofeedback (Sitaram et al., 2017): se premia lo "
          "que va un poco mejor que el reposo y se sube el listón cuando el premio se vuelve demasiado fácil. "
          "Cada ronda tiene un suelo, un cuantil del reposo suavizado del mismo modo, que crece de una ronda a "
          "otra según el nivel. El umbral parte del más alto entre el suelo y el umbral alcanzado en la ronda "
          "anterior; durante la ronda solo puede subir, cuando en los últimos 30 segundos el premio ha llegado "
          "al menos 15 puntos más a menudo que el objetivo (el 55% del tiempo en el Temari, el 65% en el Farol), "
          "y nunca baja. Los cuantiles, los objetivos, los 3 segundos y los pasos de subida se ajustaron con grabaciones de prueba hechas durante el desarrollo: son puntos de partida razonables, no valores óptimos."),
    ("h2", "Temari: el Alfa de la nuca"),
    ("p", "**Qué mide.** La potencia Alfa media de O1, O2 y Pz, en la banda personal. El premio llega cuando la "
          "media de los últimos 3 segundos supera el umbral y la relación entre la Theta y el Alfa de la nuca se "
          "mantiene por debajo del valor que durante el reposo solo se superaba en el 20% de los momentos."),
    ("p", "**Qué dicen los estudios.** El Alfa de la nuca es más fuerte en la vigilia relajada y baja cuando los "
          "ojos se abren y el cerebro procesa lo que ve (Barry et al., 2007), o cuando la atención se implica en "
          "estímulos externos o en una tarea (Foxe y Snyder, 2011; Klimesch, 1999). En los estudios sobre la "
          "meditación de atención plena (mindfulness) se encuentran con más frecuencia valores de Alfa y Theta "
          "más altos que en reposo, aunque no en todos y con métodos muy distintos entre sí (Lomas et al., "
          "2015); ya los primeros estudios sobre el zazen describían un Alfa que crece con los ojos abiertos en "
          "practicantes con experiencia (Kasamatsu y Hirai, 1966). En el paso de la vigilia al sueño, en cambio, "
          "el Alfa baja y la Theta sube (Klimesch, 1999)."),
    ("p", "**Qué no distingue la medida.** Que el Alfa suba no es una señal específica de quietud. Sube mucho al "
          "cerrar los ojos (Barry et al., 2007), y el reposo de referencia es con los ojos abiertos: con los ojos "
          "cerrados el premio llegaría sin ningún cambio de la mente, por eso se juega con los ojos abiertos y la "
          "mirada suave. Sobre los pensamientos que divagan los estudios no coinciden: en algunos, con los ojos "
          "cerrados y la atención en la respiración, la mente que divaga baja el Alfa y sube la Theta (Braboszcz "
          "y Delorme, 2011; Rodriguez-Larios y Alaerts, 2021); en otro, con principiantes, sube el Alfa "
          "(Rodriguez-Larios et al., 2021). El premio del Temari no sabe por tanto distinguir una quietud alerta "
          "de una relajación distraída, ni de la primera somnolencia mientras esta no sube la Theta."),
    ("p", "**Decisiones de diseño.** El freno para la somnolencia usa la relación entre Theta y Alfa y no la "
          "Theta sola: en la meditación a menudo crecen las dos ondas (Lomas et al., 2015), y un freno sobre la "
          "Theta sola detendría precisamente los momentos logrados, mientras que la relación sube cuando la "
          "Theta crece y el Alfa baja, como en la somnolencia. El valor del freno, el 20% más alto del reposo, "
          "es una decisión. La pelota no se mueve y cambia de color despacio, y la nieve, el árbol y el viento se "
          "mueven poco y despacio, porque las cosas en movimiento en el campo visual bajan el Alfa de la nuca: un "
          "paisaje que se agitara cuando el Alfa está bajo podría bajarlo todavía más. Por eso la señal principal "
          "es el sonido. En el reposo y en las pausas el paisaje se queda siempre igual, así la referencia se "
          "mide con el mismo estímulo."),
    ("h2", "Farol: el índice de concentración"),
    ("p", "En el Farol concentrarse quiere decir quedarse en una tarea mental silenciosa en lugar de deslizarse "
          "hacia la calma, la somnolencia o los pensamientos que divagan. El juego lo mide con un índice que "
          "combina dos señales, ambas expresadas en puntuaciones z respecto al reposo de la misma partida:"),
    ("nota", "índice = peso del Alfa × (− z del Alfa de la nuca) + peso de la Theta × (z de la Theta de la frente "
             "− z de la Theta de la nuca)"),
    ("p", "La primera parte crece cuando el Alfa de la nuca (O1, O2, Pz) baja por debajo del reposo; la segunda "
          "cuando la Theta de Fz y FCz sube más que la de la nuca. El premio llega cuando la media de los últimos "
          "3 segundos del índice supera el umbral, siempre que la Theta de la nuca no supere el reposo en una "
          "desviación estándar (el freno para la somnolencia), la frente y la nuca estén limpias, AF7 y AF8 no "
          "vean parpadeos, no haya esfuerzo de los músculos y el contacto de la frente aguante."),
    ("p", "**Qué dicen los estudios sobre el Alfa.** El Alfa de la nuca baja cuando la mente se implica. Según "
          "Klimesch (1999) su parte más rápida baja en particular con las tareas de memoria semántica, las que "
          "trabajan sobre el significado de las palabras, como buscar palabras o elementos de una categoría; "
          "según Foxe y Snyder (2011) el Alfa funciona como un filtro, que sube en las áreas que deben ignorar lo "
          "que llega de los sentidos y baja donde el procesamiento está en curso. Con la atención dirigida hacia "
          "dentro, sin embargo, el Alfa posterior puede también subir (Benedek et al., 2014; Magosso et al., "
          "2019), y el cálculo mental tiende a hacerlo subir: por eso el juego aconseja palabras o categorías y "
          "desaconseja la cuenta atrás."),
    ("p", "**Qué dicen los estudios sobre la Theta.** La Theta frontal de la línea media, la onda de 4-8 Hz que "
          "aparece sobre la frente en el centro, nace en la corteza prefrontal medial (Ishii et al., 1999) y "
          "crece con el esfuerzo mental y con la memoria de trabajo, es decir, la capacidad de tener algo en "
          "mente unos segundos mientras se usa (Klimesch, 1999; Mitchell et al., 2008). Crece también en la "
          "meditación que recoge la atención sobre un objeto (Aftanas y Golocheikine, 2001; Kubota et al., 2001), "
          "y Brandmeyer y Delorme (2020) la usaron como neurofeedback para entrenar este tipo de meditación. No "
          "en todas las personas se ve bien (Mitchell et al., 2008). La Theta que sube en toda la cabeza, sobre "
          "todo detrás, acompaña en cambio a la somnolencia y a los pensamientos que divagan (Braboszcz y "
          "Delorme, 2011; Rodriguez-Larios y Alaerts, 2021): por eso el índice solo cuenta la Theta que sube más "
          "delante que detrás, y el freno usa la Theta de la nuca."),
    ("p", "**Medidas probadas y dejadas fuera.** El índice de implicación, la relación entre la Beta y la suma de "
          "Alfa y Theta en Cz y Fz (Pope et al., 1995), en las grabaciones de prueba no distinguía la tarea del "
          "reposo, y el juego solo lo registra. La relación entre Theta y Beta usada en los protocolos de "
          "neurofeedback para el trastorno por déficit de atención e hiperactividad (TDAH) tiene un valor "
          "discutido incluso como señal de ese trastorno (Arns et al., 2013), y en las grabaciones de prueba "
          "subía durante las tareas en lugar de bajar. Los parpadeos aumentan tanto con el esfuerzo de buscar "
          "palabras como con la mente que divaga (Smilek et al., 2010), así que no pueden servir de premio y solo "
          "sirven para reconocer las perturbaciones. La potencia entre 12 y 15 Hz en Cz, el ritmo sensoriomotor "
          "de otros protocolos, en las grabaciones de prueba no tenía un pico propio y seguía al Alfa."),
    ("p", "**Decisiones de diseño: los pesos personales.** Al principio las dos partes pesan lo mismo, porque son "
          "las dos señales de implicación mental más citadas en los estudios sobre grupos de personas y ninguna "
          "de las dos vale para todo el mundo. Las medidas EEG que siguen mejor la atención cambian sin embargo "
          "de una persona a otra: lo muestran, por ejemplo, Fahimi et al. (2017) en población infantil con TDAH, "
          "y el juego retoma el principio, no el método. En cada prueba de la tarea de 30 segundos, y en cada "
          "bloque de la prueba de las tareas, el juego mide en cuántas desviaciones estándar ha bajado el Alfa "
          "de la nuca y ha subido la parte Theta respecto al reposo. Las respuestas se suman de partida en "
          "partida, ponderadas por los segundos de señal limpia, y la estimación de cada parte se acerca a una "
          "respuesta de partida igual para las dos, que cuenta como dos minutos de pruebas: con pocas pruebas "
          "los pesos se quedan casi iguales. El peso del Alfa es 0,5 más la diferencia entre las dos "
          "estimaciones, y ninguna parte baja de 0,2. Las pruebas con la Theta de la nuca alta, señal de "
          "somnolencia, no cuentan, y el juego usa las últimas 30 respuestas. Todos estos números son "
          "decisiones."),
    ("p", "**Límites.** Las dos partes del índice tienen significados que los estudios no dan por seguros, y el "
          "Alfa de la nuca baja también cuando se mira alrededor: el juego mantiene la mirada fija en el farol y "
          "suspende el premio con los movimientos de los ojos, pero no puede excluir todo efecto visual. La "
          "Theta de la frente es pequeña, y con electrodos secos está cerca, por frecuencia y por posición, de "
          "las perturbaciones de los ojos. La puntuación z se calcula sobre unos 30 segundos de reposo, que dan "
          "una estimación aproximada de su variabilidad. El índice se eligió analizando las grabaciones de prueba hechas durante el desarrollo; con otras personas y otras tareas puede responder de forma distinta, y por eso "
          "los pesos se adaptan."),
    ("h2", "Respiración: la onda del latido"),
    ("p", "**Qué mide.** La banda transmite el latido por minuto y, si los mide, los intervalos entre un latido y "
          "el siguiente (intervalos RR, en milisegundos). A partir de ellos el juego obtiene la onda del latido "
          "de cada respiración, es decir, la diferencia entre el latido más alto y el más bajo de esa "
          "respiración, y la coherencia: la parte de la variación del latido en las dos últimas respiraciones "
          "que sigue una onda regular con el periodo de la respiración, una vez quitada la deriva lenta (de 0 a "
          "1; aquí la palabra indica esta medida, no los índices de coherencia de otros programas). El premio "
          "llega en cada respiración en la que la onda alcanza la onda habitual y la coherencia es al menos 0,7. "
          "Cuando los intervalos son reales, el informe final calcula también la RMSSD, la raíz de la media de "
          "los cuadrados de las diferencias entre intervalos sucesivos: una medida que los estudios usan a "
          "menudo para la acción del nervio vago sobre el corazón, y que no entra en el premio."),
    ("p", "**Qué dicen los estudios.** La onda del latido que sigue a la respiración se llama arritmia sinusal "
          "respiratoria (RSA). Respirando despacio, en torno a 6 respiraciones por minuto, el ritmo de la "
          "respiración coincide con el de los reflejos que regulan la presión arterial y la onda se hace mucho "
          "más amplia: es la resonancia en la que se basa el biofeedback de la variabilidad del latido (Lehrer y "
          "Gevirtz, 2014; Lehrer et al., 2000). El ritmo de resonancia cambia de una persona a otra, en los "
          "adultos normalmente entre 4,5 y 6,5 respiraciones por minuto, y el método recomendado para "
          "encontrarlo pone entre los criterios principales precisamente la amplitud entre el latido más alto y "
          "el más bajo y la sincronía entre latido y respiración (Shaffer y Meehan, 2020), las dos medidas que el "
          "juego premia. Los entrenamientos de varias semanas con este biofeedback van acompañados de una "
          "reducción del estrés y de la ansiedad declarados (Goessl et al., 2017) y, en 58 estudios controlados, "
          "de efectos de pequeños a moderados, mayores para la ansiedad, la depresión y la ira (Lehrer et al., "
          "2020)."),
    ("p", "**Qué no ocurre en una sesión.** Durante una sesión la respiración lenta sube claramente la RMSSD "
          "(Laborde et al., 2022; You et al., 2021), pero el latido medio cambia poco: según un metaanálisis no "
          "baja de forma significativa durante la práctica y baja poco después de las intervenciones, que a "
          "menudo duran varias sesiones (Shao et al., 2024). Por eso el latido medio no sirve de premio, y el "
          "paisaje, las luciérnagas y las estrellas son un espejo y un estímulo. Sobre la proporción entre "
          "inspiración y espiración los resultados no coinciden: una espiración más larga aumentó la "
          "variabilidad del latido y la sensación de relajación en un estudio (Van Diest et al., 2014), no cambió "
          "el latido ni la variabilidad en dos estudios más recientes a 6 respiraciones por minuto (Meehan y "
          "Shaffer, 2024) y no supuso diferencias en la ansiedad en un entrenamiento de doce semanas (Birdee et "
          "al., 2023). Por eso el juego la trata como algo que cada persona debe probar, entre una espiración "
          "igual a la inspiración y una el doble de larga."),
    ("p", "**Qué no distingue la medida.** La amplitud de la onda depende de la acción del nervio vago, pero "
          "también de lo despacio y lo profundo que se respira (Grossman y Taylor, 2007): una onda más amplia no "
          "quiere decir por sí sola un sistema nervioso más tranquilo, y una respiración muy profunda la amplía "
          "por razones mecánicas. El umbral de coherencia premia la respiración regular que sigue a la luna más "
          "que la respiración forzada. Con las bandas que solo envían el latido por minuto, ya promediado sobre "
          "varios latidos, la onda sale más pequeña de lo que es y la RMSSD no es fiable (capítulo 2)."),
    ("p", "**Decisiones de diseño.** La onda habitual es la mediana de las últimas cinco sesiones; los días en "
          "que la onda es más baja, el premio va a las mejores respiraciones de la sesión, las que superan la "
          "mediana de las doce últimas. El umbral de coherencia 0,7 está entre los valores observados en las "
          "sesiones de prueba siguiendo a la luna (0,8-0,95) y respirando libremente (0,3-0,5). La búsqueda de la "
          "respiración alterna tramos de 40 segundos de la mejor respiración conocida y de una respiración "
          "cercana, y solo cambia de referencia después de dos victorias: es una versión abreviada de los "
          "protocolos estándar, que prueban cada ritmo durante unos dos minutos, y su fiabilidad no se ha "
          "verificado. También los datos sobre la estabilidad del ritmo de resonancia en el tiempo son todavía "
          "escasos (Shaffer y Meehan, 2020)."),
    ("p", "**El paisaje y el latido de reposo.** El paisaje compara el latido medio de los últimos 10 segundos "
          "con tu latido de reposo, la mediana de las escuchas de las sesiones en las que sentías calma. El "
          "juego usa la mediana de varios días porque el latido en reposo cambia de un día a otro con el sueño, "
          "el cansancio o la actividad física, y para seguir el estado de una persona se recomiendan medias de "
          "varios días en lugar de valores sueltos (Buchheit, 2014). Las reglas de las luciérnagas y las "
          "estrellas (un nuevo mínimo de los últimos 3 minutos, una vuelta a bajar de 7 latidos después de una "
          "subida, 20 segundos seguidos en reposo) son decisiones de diseño ajustadas con pocas sesiones de prueba; una luciérnaga puede encenderse también por las oscilaciones espontáneas del latido."),
    ("p", "**Cómo leer el resultado.** La comparación entre el latido de la escucha y el del último minuto hay "
          "que leerla con prudencia: quien empieza con agitación tiende a ver bajar el latido solo por estar "
          "en posición sentada y sin moverse, con o sin respiración guiada. Para la sesión concreta dice más la valoración de "
          "la agitación antes y después; con el tiempo cuenta si la agitación de partida cambia a lo largo de las "
          "semanas, que es también lo que miden los estudios sobre los entrenamientos."),
    ("h2", "Qué entrena cada juego y cómo saber si funciona"),
    ("p", "El premio compara cada momento con tu reposo de ese día, y el umbral se adapta: un premio frecuente "
          "por sí solo dice poco. Cuentan cuánto supera la medida el reposo dentro de una partida y cómo cambia "
          "esa ganancia con el tiempo, junto con cómo te sientes, que el juego pregunta con la valoración de "
          "antes y de después."),
    ("tab", [
        "Juego",
        "Qué entrena",
        "Señal en una partida",
        "Señal con el tiempo",
    ], [
        [
            "Temari",
            "la quietud despierta: mente tranquila pero alerta",
            "el Alfa de la nuca sube sobre el reposo en cada ronda, más en las últimas; el freno para la "
            "somnolencia interviene poco",
            "con las semanas la ganancia sobre el reposo crece, o la pelota se colorea antes en la ronda; la "
            "valoración de calma después de la partida sube",
        ],
        [
            "Farol",
            "mantenerse en una tarea mental",
            "el índice sube sobre el reposo, el Alfa de la nuca baja, poca somnolencia",
            "la ganancia crece o llega antes; la prueba de la tarea responde con claridad más a menudo",
        ],
        [
            "Respiración",
            "calmarse con la respiración",
            "muchas respiraciones con la onda amplia y regular; la agitación después es más baja que antes",
            "la agitación de partida baja con las semanas; la onda habitual se mantiene estable o crece; la mejor "
            "respiración se estabiliza",
        ],
    ], [2.4, 3.8, 5.2, 5.2]),
    ("p", "Una evolución se lee sobre muchas partidas, jugadas a ser posible a la misma hora y en condiciones "
          "parecidas: la señal cambia con el sueño, el café, el contacto de los electrodos y el nivel elegido, y "
          "una sola partida dice poco. La comparación de la «Evolución» en el Diario, las últimas cinco partidas "
          "frente a las cinco anteriores, es una primera indicación y no una demostración. También un premio que "
          "crece hay que leerlo con prudencia: puede crecer porque se aprende, pero también porque ese día el "
          "reposo estaba más agitado y superarlo era más fácil. Lo que se entrena es reconocer y volver a "
          "encontrar un estado. Los estudios sobre los programas de entrenamiento de la mente no muestran mejoras "
          "de la atención, la memoria o la inteligencia en la vida diaria (Melby-Lervåg et al., 2016; Simons et "
          "al., 2016), y para el neurofeedback la misma pregunta sigue abierta (Thibault y Raz, 2017)."),
    ("h2", "Límites comunes a los tres juegos"),
    ("ul", [
        "Los umbrales, los frenos, los pesos y las reglas de los premios se ajustaron con grabaciones de prueba hechas durante el desarrollo y todavía no se han verificado en un grupo de personas.",
        "La placa usa electrodos secos y una sola referencia, y su señal no se ha comparado con un EEG de "
        "laboratorio grabado al mismo tiempo.",
        "Los artefactos se reconocen con umbrales sencillos: alguna perturbación pequeña puede pasar, y algún "
        "tramo limpio puede descartarse.",
        "El vínculo entre las medidas elegidas y la quietud, la concentración o la calma está documentado en los "
        "estudios sobre grupos de personas, pero ninguna medida es específica: el mismo cambio puede tener "
        "causas distintas en personas distintas.",
        "Ryōkan no se ha probado en un estudio controlado, y la eficacia del neurofeedback fuera de la sesión "
        "sigue en discusión.",
    ]),
    ("h1", "9. Las perturbaciones durante el juego"),
    ("p", "Cuando el juego ve una perturbación, ese cuarto de segundo no se mide ni se premia. Durante la ronda "
          "no aparece ningún aviso, para no distraer; en la pausa el juego dice cuánto tiempo se ha perdido y "
          "sobre todo por qué perturbación. Basta con volver a la calma y a la inmovilidad."),
    ("tab", [
        "Perturbación",
        "Qué ha visto el juego",
    ], [
        [
            "un electrodo no toca",
            "la señal ha alcanzado el límite de la placa",
        ],
        [
            "cabeza en movimiento",
            "el giroscopio de la placa ha notado un movimiento",
        ],
        [
            "postura cambiada",
            "la cabeza se ha inclinado más de 12 grados respecto al reposo",
        ],
        [
            "músculos tensos",
            "actividad muscular (25-45 Hz) en la mitad de los electrodos o más",
        ],
        [
            "frente o mandíbula tensas",
            "actividad muscular en un electrodo",
        ],
        [
            "ojos en movimiento",
            "ondas lentas (0,5-6 Hz) típicas de los parpadeos y de los movimientos de los ojos; en el Farol también "
            "las que solo ven AF7 y AF8",
        ],
        [
            "contacto de la frente (Farol)",
            "el zumbido de red en Fz o FCz ha subido más de 4 veces respecto al reposo",
        ],
    ], [5.0, 11.6]),
    ("h1", "10. Los datos guardados"),
    ("h2", "El diario"),
    ("p", "El botón «Diario» de la pantalla inicial reúne las partidas de la persona que juega. Las partidas de "
          "prueba sin casco y las sesiones de Respiración de menos de un minuto no aparecen."),
    ("img", "diario.png", "El diario: partidas una a una, calendario del mes y evolución"),
    ("ul", [
        "«Partidas» muestra una partida cada vez, separadas por juego (Temari, Farol, Respiración): fecha, "
        "duración, los resultados y la explicación de la pantalla final, el gráfico del premio ronda por ronda "
        "o del pulso. Las flechas, en pantalla o en el teclado, pasan a la partida anterior o siguiente. "
        "«Informe completo» abre el informe detallado guardado con la partida.",
        "Debajo del gráfico hay un campo para una nota personal (por ejemplo «poco sueño», «después de cenar»): "
        "se guarda con el botón, con Intro o al pasar a otra partida, y queda en el archivo de la partida.",
        "«Calendario» muestra el mes con un punto de color por cada juego en los días en que has jugado, y la "
        "cuenta del mes. Un clic en un día lista sus partidas; un clic en una partida la abre.",
        "«Evolución» pone en fila las últimas veinte partidas de un juego: para Temari y Farol la parte del "
        "tiempo con el premio, para Respiración cuánto ha cambiado el pulso desde la escucha hasta el último "
        "minuto. Debajo, las valoraciones dadas antes y después. Una evolución se lee sobre muchas partidas: "
        "una sola dice poco.",
    ]),
    ("p", "Todo va a la carpeta de datos, **Documentos\\Ryokan\\dati** si no has elegido otra, en una subcarpeta "
          "por persona. Las pruebas con la señal simulada o repetida van a carpetas con «-simulate» y no se "
          "mezclan con los datos reales. El botón «Abrir la carpeta de datos» de los Ajustes la abre."),
    ("tab", [
        "Ruta",
        "Contenido",
    ], [
        [
            "<persona>\\ryokan-temari\\AAAA-MM-DD\\partita_HHMMSS.csv",
            "Señal en bruto, con filas como las de la Knight Board (EEG, acelerómetro, giroscopio, tiempo, "
            "marcadores)",
        ],
        [
            "…\\partita_HHMMSS.json",
            "El contexto: montaje, electrodos, pinza, calibración usada, control del contacto, nivel, umbrales y "
            "sus ajustes, resultados de cada ronda",
        ],
        [
            "…\\partita_HHMMSS_feedback.csv",
            "Cada cuarto de segundo: fase, medida, umbral, premio, perturbación y motivo, Alfa, Theta, las dos "
            "partes del índice del Farol y el índice de implicación",
        ],
        [
            "…\\partita_HHMMSS_rapporto.png y .md",
            "El informe: medida y umbral en el tiempo, Alfa de la nuca y de la frente, zumbido de red minuto a "
            "minuto",
        ],
        [
            "<persona>\\ryokan-lanterna\\…",
            "Como arriba, para el Farol",
        ],
        [
            "<persona>\\ryokan-respiro\\…\\respiro_HHMMSS*",
            "Latido (_battito.csv), intervalos entre latidos (_rr.csv), EEG si estaba puesto el casco, informe",
        ],
        [
            "<persona>\\ryokan-prova-compiti\\…",
            "La prueba de las tareas (modo desarrollador)",
        ],
        [
            "<persona>\\ryokan-contatto\\…",
            "Los controles del contacto, con la señal en bruto",
        ],
        [
            "<persona>\\prova-artefatti\\…",
            "Las calibraciones del día",
        ],
        [
            "<persona>\\taratura_artefatti.json",
            "El historial de las calibraciones",
        ],
        [
            "<persona>\\ryokan_progressi.json",
            "Progresos: segundos en color, puntadas de bordado, pelotas terminadas, campanillas, minutos de "
            "respiración, mejor respiración, onda habitual, latido al principio y al final de cada sesión",
        ],
    ], [7.4, 9.2]),
    ("p", "**La comparación frente-nuca.** El informe del Temari muestra cuánto se parece el Alfa de la frente "
          "(AF7, AF8) al de la nuca. Si el parecido es alto, una parte de lo que colorea la pelota podría venir de "
          "los ojos más que de la nuca."),
    ("h1", "11. Prueba sin casco y modo desarrollador"),
    ("p", "**Probar sin casco.** Solo se puede elegir con el modo desarrollador activado (Ajustes). El juego genera una señal falsa con una onda Alfa y algún parpadeo. Manteniendo "
          "pulsada R la mente simulada se calma (el Alfa crece), con F se concentra (la Theta y la Beta de la "
          "frente suben), con S se adormece (la Theta de la nuca sube). En la calibración simulada los gestos "
          "aparecen solos con cada pitido; la tecla N hace que se «olviden», para ver cómo el juego pide repetir "
          "un paso. Sirve para ver cómo funciona el juego, o para enseñarlo. En la Respiración simula el EEG "
          "(mismas teclas) y elige por sí sola el latido «Simulado (prueba)», un latido falso que sigue a la luna; "
          "las flechas ↑ y ↓ lo suben o lo bajan, y al soltarlas se mantiene donde está. También se puede usar una banda real. «Simulado (prueba)» solo aparece en el modo desarrollador. Arriba, en el centro de la barra, el letrero "
          "«PRUEBA SIN CASCO» recuerda que la señal es falsa; al repetir una grabación el letrero es "
          "«REPETICIÓN»."),
    ("p", "**Modo desarrollador.** Permite volver a jugar grabaciones guardadas, probar qué tarea mental funciona "
          "mejor para ti y comprobar si el premio sigue de verdad a la mente. Se activa en los Ajustes y añade:"),
    ("ul", [
        "**Volver a jugar una grabación**: el juego vuelve a leer una grabación real como si fuera en directo. "
        "En los Ajustes, «Repetición» elige la grabación: cada clic pasa a la anterior.",
        "**Prueba de las tareas**: desde la elección del juego, cinco bloques de 2 minutos mirando el farol "
        "quieto (reposo, palabras con una letra, cosas de una categoría, números hacia atrás, de nuevo reposo). "
        "El informe dice qué tarea sube más tu índice del Farol (bajada del Alfa de la nuca y Theta de la "
        "frente respecto a la nuca) y, si la diferencia es clara, un botón la establece como tarea del Farol. "
        "Muestra también cómo se mueve tu Alfa con cada tarea, y el segundo reposo dice si la señal ha cambiado "
        "durante la prueba. Si una gran parte de la prueba se ha descartado por parpadeos, el informe lo dice: "
        "contar y buscar palabras hace parpadear más, y conviene mantener la mirada quieta en el farol o "
        "entornar los ojos. Una sola prueba es orientativa: conviene repetirla en días distintos.",
        "**Prueba de honestidad**: en la partida siguiente la pelota sigue los premios grabados de una partida "
        "anterior, no tu mente. Al final el juego pregunta si la pelota te seguía de verdad. Sirve para "
        "entender cuánto se nota la diferencia; la respuesta se guarda con la partida.",
    ]),
    ("h1", "12. Problemas frecuentes"),
    ("tab", [
        "Problema",
        "Qué hacer",
    ], [
        [
            "«No consigo conectar la placa»",
            "Placa encendida, cable conectado, ninguna otra app abierta en el mismo puerto (tampoco el Visualizer "
            "de NeuroPawn). Comprueba el puerto en los Ajustes: al lado aparecen los encontrados. En Linux: permiso "
            "sobre el puerto serie (grupo dialout).",
        ],
        [
            "Muchos electrodos con «no nota los dientes» o «saturado»",
            "Aparta el pelo bajo las puntas, presiona ligeramente el casco, añade gel; comprueba la pinza de la "
            "oreja.",
        ],
        [
            "Zumbido alto en casi todos los electrodos",
            "Desenchufa el cargador del portátil, comprueba la pinza y los cables en la placa. Si el control del "
            "contacto dice que el zumbido está en la otra frecuencia, cambia «Red 50/60 Hz» en los Ajustes.",
        ],
        [
            "El premio no llega casi nunca, o casi siempre",
            "En las primeras rondas es normal que el premio sea raro: el umbral parte de tu reposo. Prueba el nivel "
            "Fácil, o Difícil si llega siempre. Si muchos tramos están perturbados, rehaz la calibración o el "
            "control del contacto.",
        ],
        [
            "La banda Bluetooth no aparece",
            "Bluetooth del ordenador encendido, banda puesta y humedecida, ninguna otra app (o teléfono) conectada "
            "a la banda.",
        ],
        [
            "La banda ANT+ no aparece",
            "Llave conectada antes de pulsar Empezar; en Windows, controlador WinUSB instalado con Zadig; Garmin "
            "Express y Zwift cerrados. Si aparece «Access denied», otro programa tiene la llave: ciérralo, o saca y "
            "vuelve a conectar la llave.",
        ],
        [
            "La llave ANT+ recibe pocos latidos",
            "Comprueba el canal del wifi: si es 10, 11 o 12, pon el router en un canal entre 1 y 5, usa los 5 GHz o "
            "apaga el wifi mientras juegas (capítulo 2, Banda cardiaca). Mantén la llave cerca de la banda.",
        ],
        [
            "La partida se detiene: «La señal se ha interrumpido»",
            "Comprueba el cable USB y que la placa esté encendida y cargada, luego R para volver a conectarla. La "
            "partida sigue sola cuando vuelven los datos.",
        ],
        [
            "La ventana no se abre",
            "Windows: inicia «Ryokan (con messaggi).bat» y lee el error, o %APPDATA%\\Ryokan\\errori.log. macOS: "
            "Ryokan.command. Linux: inicia Ryokan.sh desde un terminal.",
        ],
        [
            "macOS dice que la aplicación está dañada",
            "Ver el capítulo 3, macOS: comando xattr.",
        ],
        [
            "No hay sonido",
            "Volumen en los Ajustes; los sonidos ambientales se pueden apagar sin apagar los demás.",
        ],
    ], [5.2, 11.4]),
    ("h2", "Informar de un problema o una idea"),
    ("p", "«Informar de un problema», en «Cómo se juega» y en «Créditos», prepara la información técnica que "
          "necesita el desarrollador: versión, sistema, ajustes y los últimos errores del programa, limpios de "
          "nombres y carpetas. El texto se ve entero antes de salir del juego y no contiene datos de las "
          "partidas. Se abre en GitHub (github.com/ryokan-game/ryokan), donde los informes son públicos y hace "
          "falta una cuenta, o en un correo a ryokan@spaceof.info, o se guarda en un archivo."),
    ("p", "Si el desarrollador pide los datos de una partida para entender un problema, en el Diario está «Enviar "
          "al desarrollador». El juego explica qué contiene el archivo, pide el consentimiento explícito y "
          "prepara un archivo .zip sin nombre, notas, fechas ni horas; el archivo lo adjuntas tú a un correo. Las "
          "grabaciones de EEG y del pulso pueden referirse a la salud: los detalles están en «Aviso sobre los "
          "datos», en los Créditos. No adjuntes nunca archivos de las partidas en GitHub."),
    ("h1", "13. Licencia, créditos y agradecimientos"),
    ("p", "Ryōkan © 2026 Davide Casciano. El código se distribuye con la licencia [PolyForm Noncommercial "
          "1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/): se puede usar, estudiar, modificar "
          "y compartir con fines no comerciales (uso personal, estudio, investigación, entidades sin ánimo de "
          "lucro), citando al autor. Textos, traducciones, guía y gráfica original tienen la licencia [Creative "
          "Commons Atribución-NoComercial-CompartirIgual 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) "
          "(CC BY-NC-SA 4.0). Para un uso comercial hace falta el permiso del autor. El código se escribió y se "
          "revisó con la ayuda de LLM (Claude, Anthropic)."),
    ("p", "Ryōkan funciona con la placa **NeuroPawn Knight Board**, ideada por NeuroPawn y por su fundador "
          "**Abdallah Alwan**: [www.neuropawn.tech](https://www.neuropawn.tech/), comunidad de "
          "[Discord](https://discord.gg/Z4nXJreqXu). Ryōkan es un proyecto independiente."),
    ("ul", [
        "Imágenes: caligrafía de Ryōkan Taigu y cuatro estampas de Utagawa Hiroshige, The Metropolitan Museum "
        "of Art, dominio público (CC0).",
        "Sonidos: Jnn (CC BY 2.1 JP), Membeth (CC0), Glaneur de sons (CC BY 3.0), de Wikimedia Commons.",
        "Tipografías: Shippori Mincho y Source Sans 3, SIL Open Font License 1.1.",
        "Bibliotecas: BrainFlow (MIT), pygame-ce (LGPL 2.1), NumPy (BSD), Matplotlib (tipo PSF), Pillow "
        "(MIT-CMU), Bleak (MIT), pySerial (BSD), openant (MIT), pyusb (BSD) y sus dependencias; en la versión "
        "portátil también Python (PSF).",
        "Poemas de Ryōkan (dominio público), traducidos para el juego.",
    ]),
    ("p", "La lista completa, con autores, títulos y enlaces, está en el archivo CREDITOS_ES.md."),
    ("h2", "Contacto"),
    ("p", 'Para preguntas, ideas y problemas: ryokan@spaceof.info, o los avisos en GitHub (github.com/ryokan-game/ryokan); desde el juego, con «Informar de un problema» (capítulo 12).'),
    ("h2", "Ejemplos de bibliografía de referencia"),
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
