# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Testi dell'interfaccia in italiano, inglese, francese e spagnolo (ryokan/testi/<lingua>.json)."""
import json

from .config import CARTELLA_PACCHETTO

LINGUE = {"it": "Italiano", "en": "English", "fr": "Français", "es": "Español"}
_testi = {}
_lingua = ["it"]


def _carica(cod):
    if cod not in _testi:
        try:
            _testi[cod] = json.load(open(CARTELLA_PACCHETTO / "testi" / f"{cod}.json", encoding="utf-8"))
        except Exception:
            _testi[cod] = {}
    return _testi[cod]


def imposta(cod):
    _lingua[0] = cod if cod in LINGUE else "it"


def attuale():
    return _lingua[0]


def t(chiave, **kw):
    s = _carica(_lingua[0]).get(chiave)
    if s is None:
        s = _carica("it").get(chiave, chiave)
    if isinstance(s, list):
        return s
    try:
        return s.format(**kw) if kw else s
    except Exception:
        return s
