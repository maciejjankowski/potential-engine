#!/usr/bin/env python3
"""Strażnik: blokuje zapis pliku, w którym wygląda na to, że jest hasło albo klucz.

Claude Code przekazuje na wejściu JSON z opisem zapisu. Kod wyjścia 2 = zablokuj i powiedz AI dlaczego.
Przerób listę WZORCE na własne potrzeby. Tak działa każdy strażnik: jedna wpadka -> jedna reguła, która ją blokuje.
"""
import json, re, sys

WZORCE = [
    r"(?i)(hasło|haslo|password)\s*[:=]\s*\S+",
    r"(?i)(api[_-]?key|token|secret)\s*[:=]\s*\S{8,}",
    r"sk-[A-Za-z0-9]{20,}",
]

dane = json.load(sys.stdin)
wejscie = dane.get("tool_input", {})
tresc = " ".join(str(wejscie.get(k, "")) for k in ("content", "new_string"))
for wzor in WZORCE:
    if re.search(wzor, tresc):
        print("Strażnik: ten zapis wygląda na hasło albo klucz. Nie zapisuj go w plikach; trzymaj je w menedżerze haseł.", file=sys.stderr)
        sys.exit(2)
sys.exit(0)
