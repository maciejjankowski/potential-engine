# Folder startowy: pierwsza konfiguracja do pracy z AI

Pliki-wzory do uzupełnienia własnymi słowami. Asystent AI czyta je na początku każdej rozmowy, więc nie musisz się tłumaczyć od zera.

## Jak pobrać

Na stronie repozytorium kliknij zielony przycisk **Code**, potem **Download ZIP**, i rozpakuj folder na swoim komputerze. Konto na GitHubie nie jest potrzebne.

## Cztery kroki

1. **Otwórz asystenta, który czyta folder.** Claude Code (albo inne narzędzie, które czyta pliki w katalogu projektu). Uruchom go w tym folderze. Plik `CLAUDE.md` przeczyta sam i z niego dowie się o pozostałych.
2. **Napisz plik reguł: kim jesteś.** Uzupełnij `REGULY.md` (kim jesteś, czego oczekujesz, dziesięć linii wystarczy), `jak-pracuje.md` (kiedy pracujesz, w jakiej formie chcesz odpowiedzi) i `o-mnie.md` (instrukcja obsługi Ciebie, jedno zdanie na pytanie).
3. **Każdą dłuższą pracę kończ notatką przekazania:** co zrobione, co czeka, co otwarte. Wzór: `PRZEKAZANIE.md`, notatki trafiają do `przekazania/`. W Claude Code wystarczy napisać "zapisz przekazanie" (umiejętność w `.claude/skills/przekazanie/`). Następna rozmowa zaczyna od tej notatki.
4. **Błąd się powtarza? Dodaj strażnika, który go blokuje.** Przykład w `.claude/hooks/straznik_hasla.py`: Claude Code nie zapisze pliku, w którym widać hasło albo klucz. Włącza go `.claude/settings.json`. Najpierw spróbuj jedną linią w `REGULY.md`; strażnik jest na to, co wraca mimo reguły.

## Co jeszcze tu jest

- `pamiec/` - jeden fakt w jednym pliku, spis w `pamiec/INDEKS.md`. AI dopisuje tu to, czego się o Tobie dowie.
- `kontakty/` - karta osoby, z którą pracujesz najczęściej. Wzór: `kontakty/przyklad-osoba.md`.

Nie wpisuj tu haseł, numerów kont ani danych, których nie pokazałbyś współpracownikowi.

Pliki są do dowolnego użytku i przeróbek.
