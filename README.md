# Aufkleber-App für Königreich Legacy

Eigenständige Version des Aufkleber-Trackers fürs iPhone (Home-Bildschirm-App).
Der Spielstand liegt nur auf dem Gerät. Mit „Alle Königreiche sichern“ regelmäßig eine Sicherung anlegen.

- `quelle/aufkleber.html`: gemeinsame Quelle (identisch mit dem Claude-Tracker)
- `quelle/bauen.py`: erzeugt daraus `index.html`, `manifest.json` und die Symbole
  (`python3 quelle/bauen.py quelle/aufkleber.html .`)
