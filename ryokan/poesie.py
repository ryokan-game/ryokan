# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Poesie di Ryōkan Taigu (1758-1831): testi originali di pubblico dominio, con lettura e traduzioni (italiano, inglese, francese, spagnolo) fatte per
questo gioco. Una a fine partita, scelta secondo la stagione."""
import random

POESIE = {
    "primavera": [
        {"jp": "霞立つ　永き春日を　子供らと\n手毬つきつつ　この日暮らしつ",
         "romaji": "kasumi tatsu / nagaki haruhi o / kodomora to / temari tsukitsutsu / kono hi kurashitsu",
         "it": "Sale la foschia: il lungo giorno di primavera,\ncon i bambini, facendo rimbalzare la palla,\nl'ho passato tutto così.",
         "en": "Mist rising, the long spring day:\nwith the children, bouncing the temari ball,\nI have spent it all.",
         "fr": "La brume se lève : le long jour de printemps,\navec les enfants, en faisant rebondir la balle,\nje l'ai passé tout entier.",
         "es": "Se alza la bruma: el largo día de primavera,\ncon los niños, haciendo botar la pelota,\nlo he pasado entero."},
        {"jp": "この里に　手毬つきつつ　子供らと\n遊ぶ春日は　暮れずともよし",
         "romaji": "kono sato ni / temari tsukitsutsu / kodomora to / asobu haruhi wa / kurezu tomo yoshi",
         "it": "In questo villaggio, facendo rimbalzare la palla,\ngiocando con i bambini: questo giorno di primavera\npuò anche non finire mai.",
         "en": "In this village, bouncing the temari ball,\nplaying with the children: this spring day\nmay never end, and that is fine.",
         "fr": "Dans ce village, en faisant rebondir la balle,\nen jouant avec les enfants : ce jour de printemps\npeut bien ne jamais finir.",
         "es": "En esta aldea, haciendo botar la pelota,\njugando con los niños: este día de primavera\npuede no acabar nunca."},
        {"jp": "散る桜　残る桜も　散る桜",
         "romaji": "chiru sakura / nokoru sakura mo / chiru sakura",
         "it": "Cadono i fiori di ciliegio:\nanche quelli che restano\nsono fiori che cadono.",
         "en": "Cherry blossoms fall:\nthe ones that remain, too,\nare blossoms that fall.",
         "fr": "Les fleurs de cerisier tombent :\ncelles qui restent aussi\nsont des fleurs qui tombent.",
         "es": "Caen las flores del cerezo:\ntambién las que quedan\nson flores que caen."},
    ],
    "estate": [
        {"jp": "夏の夜や　蚤を数へて　明かしけり",
         "romaji": "natsu no yo ya / nomi o kazoete / akashikeri",
         "it": "Notte d'estate:\ncontando le pulci\nho fatto l'alba.",
         "en": "Summer night:\ncounting the fleas\nuntil dawn.",
         "fr": "Nuit d'été :\nen comptant les puces\nj'ai attendu l'aube.",
         "es": "Noche de verano:\ncontando las pulgas\nllegué al alba."},
        {"jp": "この里に　手毬つきつつ　子供らと\n遊ぶ春日は　暮れずともよし",
         "romaji": "kono sato ni / temari tsukitsutsu / kodomora to / asobu haruhi wa / kurezu tomo yoshi",
         "it": "In questo villaggio, facendo rimbalzare la palla,\ngiocando con i bambini: questo giorno\npuò anche non finire mai.",
         "en": "In this village, bouncing the temari ball,\nplaying with the children: this day\nmay never end, and that is fine.",
         "fr": "Dans ce village, en faisant rebondir la balle,\nen jouant avec les enfants : ce jour\npeut bien ne jamais finir.",
         "es": "En esta aldea, haciendo botar la pelota,\njugando con los niños: este día\npuede no acabar nunca."},
    ],
    "autunno": [
        {"jp": "裏を見せ　表を見せて　散る紅葉",
         "romaji": "ura o mise / omote o misete / chiru momiji",
         "it": "Mostra il rovescio,\nmostra il dritto, e cade:\nfoglia d'acero.",
         "en": "Showing its back,\nthen showing its front,\nthe maple leaf falls.",
         "fr": "Montrant son revers,\npuis montrant sa face,\nla feuille d'érable tombe.",
         "es": "Muestra el revés,\nmuestra el derecho, y cae:\nhoja de arce."},
        {"jp": "焚くほどは　風がもてくる　落葉かな",
         "romaji": "taku hodo wa / kaze ga motekuru / ochiba kana",
         "it": "Quanto basta per il fuoco\nme lo porta il vento:\nfoglie cadute.",
         "en": "Enough for the fire\nthe wind brings to me:\nfallen leaves.",
         "fr": "Assez pour le feu,\nle vent me l'apporte :\nfeuilles mortes.",
         "es": "Lo bastante para el fuego\nme lo trae el viento:\nhojas caídas."},
    ],
    "inverno": [
        {"jp": "盗人に　取り残されし　窓の月",
         "romaji": "nusubito ni / torinokosareshi / mado no tsuki",
         "it": "Il ladro\nl'ha lasciata qui:\nla luna alla finestra.",
         "en": "The thief\nleft it behind:\nthe moon at the window.",
         "fr": "Le voleur\nl'a laissée derrière lui :\nla lune à la fenêtre.",
         "es": "El ladrón\nla dejó aquí:\nla luna en la ventana."},
        {"jp": "焚くほどは　風がもてくる　落葉かな",
         "romaji": "taku hodo wa / kaze ga motekuru / ochiba kana",
         "it": "Quanto basta per il fuoco\nme lo porta il vento:\nfoglie cadute.",
         "en": "Enough for the fire\nthe wind brings to me:\nfallen leaves.",
         "fr": "Assez pour le feu,\nle vent me l'apporte :\nfeuilles mortes.",
         "es": "Lo bastante para el fuego\nme lo trae el viento:\nhojas caídas."},
    ],
}


def scegli(stagione, seme=None):
    return random.Random(seme).choice(POESIE[stagione])
