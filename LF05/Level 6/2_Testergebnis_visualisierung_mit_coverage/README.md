# Coverage.py Example

Dieses Projekt zeigt, wie man die Testabdeckung in einem Python-Projekt mit Coverage.py visualisiert.

## Voraussetzungen

Installiere die notwendigen Pakete:

```bash
pip install coverage
pip install unittest
```

## Codebasis

Das Projekt besteht aus einem Modul `my_module.py`, das grundlegende mathematische Operationen implementiert, und einer Testdatei `test_my_module.py`, die diese Funktionen testet.

## Testen und Abdeckung visualisieren

Führe die Tests mit Coverage.py aus und generiere einen Bericht über die Testabdeckung:

```bash
coverage run -m unittest discover
coverage report
coverage html
```

nach dem du den Code angepasst hast und erneut testen willst muss die ".coverage" gelöscht werden oder folgendes eingegeben werden:

```bash
coverage erase
coverage run -m unittest discover
coverage report
coverage html

```


Der Befehl `coverage html` erstellt eine HTML-Datei, die die Testabdeckung visualisiert. Öffne die Datei `htmlcov/index.html` in deinem Browser, um den Bericht anzuzeigen.

## Erklärung der farblichen Markierungen

Im generierten HTML-Bericht werden die Codezeilen farblich markiert:

- **Grün:** Die Zeile wurde durch die Tests abgedeckt.
- **Rot:** Die Zeile wurde nicht durch die Tests abgedeckt.

## Übung

1. Schau dir den generierten HTML-Bericht an und identifiziere Bereiche, die nicht durch Tests abgedeckt sind.
2. Schreibe zusätzliche Tests, um die Testabdeckung zu verbessern.
3. Generiere den Bericht erneut und vergleiche die Ergebnisse.

Viel Spaß beim Testen!