# Infrastrukturkarte EXA und ODA

**➜ [Zur Ansicht: Rack-Ansicht, Raumplan, Systeme, Datenbanken](ansicht/README.md)**

Interaktive Ansicht der Exadata- und ODA-Systeme: Racks in Frontansicht, Topologie,
Datenbanken und Raumplan. Die Daten liegen als Markdown-Tabellen im Ordner `daten/`;
sie werden mit den Inventarskripten erzeugt und von Hand in die Dateien eingefügt.

## Ansicht direkt auf GitHub (Markdown)

Der Ordner `ansicht/` wird automatisch erzeugt: Nach jedem Commit in `daten/` startet die
GitHub Action „Ansicht erzeugen“ (`.github/workflows/ansicht.yml`), führt
`erzeuge_ansicht.py` aus und committet das Ergebnis. Nach etwa einer Minute ist der neue
Stand sichtbar (Reiter *Actions* zeigt den Lauf).

- `ansicht/README.md` – Rack-Ansicht aller Racks je Serverraum (eine Zeile je HE), Raumplan,
  Systeme, Datenbanken und Data-Guard-Diagramm
- `ansicht/systeme/<SYSTEM>.md` – Topologie als Mermaid-Diagramm, Cluster, Datenbanken,
  Server, VMs, Storage, Netzwerk
- `ansicht/racks/<RACK>.md` – Frontansicht eines Racks mit freien Bereichen

Die Dateien in `ansicht/` nicht von Hand bearbeiten; sie werden bei jedem Lauf überschrieben.
Falls die Action nicht committen darf: *Settings → Actions → General → Workflow permissions*
auf „Read and write permissions“ stellen. Lokal geht es auch: `python3 erzeuge_ansicht.py`.

Die interaktive Version (`index.html`) bleibt zusätzlich nutzbar (siehe unten).

## Aufbau

```
index.html                     interaktive Ansicht (liest alle Dateien aus daten/)
erzeuge_ansicht.py             erzeugt ansicht/ aus daten/ (läuft per GitHub Actions)
.github/workflows/ansicht.yml  GitHub Action dazu
ansicht/                       erzeugte Markdown-Ansicht – nicht von Hand bearbeiten
daten/
  systeme.txt                  Liste der angezeigten Systeme, ein Name pro Zeile
  EXA01/                       je System vier Dateien aus den Skripten:
    systeme.md                   inv_systeme.sh -f md
    komponenten.md               inv_komponenten.sh -f md
    cluster.md                   inv_cluster.sh -f md
    datenbanken.md               inv_datenbanken.sh -f md
    vms.md                       optional: VMs auf den KVM-Hosts (Spalte „Host“ = physischer Server)
  EXA02/ … EXA07/  ODA01/ …  ODA02/ …
  manuell/                     von Hand gepflegt, für alle Systeme:
    racks.md                     Racks und Standorte
    systeme.md                   Rolle und Dokumentation je System
    komponenten.md               Rack, HE, Bemerkungen, Links; Switches, PDUs, Storage Shelves
    datenbanken.md               Umgebung, Data Guard, Backup, Verantwortliche, Links
skripte/inventory/             Inventarskripte (auf den Systemen unter /dba/skripte/inventory)
```

Die mitgelieferten Dateien in `daten/` enthalten **fiktive Testdaten** (7 Exadata-Systeme X8M bis X11M in verschiedenen Größen, zwei davon mit KVM, zwei mit ZFS Storage, Data Guard zwischen DC1 und DC2, dazu 2 ODA). Sie werden nach und nach
durch die Ausgabe der Skripte ersetzt.

## Interaktive Ansicht (index.html) öffnen

**GitHub Pages:** *Settings → Pages → Build and deployment → Deploy from a branch*,
Branch `main`, Ordner `/ (root)`. Nach etwa einer Minute ist die Seite unter
`https://<benutzer>.github.io/<repository>/` erreichbar.

> **Achtung:** Eine GitHub-Pages-Seite ist öffentlich im Internet erreichbar, auch wenn das
> Repository privat ist. Nur GitHub Enterprise Cloud kann den Zugriff auf Pages auf
> Mitglieder der Organisation beschränken. Mit echten Hostnamen, IP-Adressen und
> Seriennummern daher Pages nur mit Enterprise-Zugriffsbeschränkung nutzen, sonst lokal.

**Lokal:** Repository klonen und im Ordner einen kleinen Webserver starten:

```bash
git clone https://github.com/<benutzer>/<repository>.git
cd <repository>
python3 -m http.server 8000
```

Dann `http://localhost:8000` im Browser öffnen. Ein Doppelklick auf `index.html` genügt
nicht: Der Browser erlaubt einer lokal geöffneten Datei nicht, die Dateien aus `daten/` zu lesen.

Die Markdown-Dateien selbst zeigt GitHub im Repository direkt als Tabellen an.

## Daten aktualisieren

1. Auf dem System das Skript starten (als root), z. B.

   ```bash
   cd /dba/skripte/inventory
   bash ./inv_komponenten.sh -f md 2>/dev/null
   ```

   oder den zuletzt gespeicherten Stand ausgeben:

   ```bash
   cat /dba/skripte/inventory/ausgabe/EXA01/komponenten/aktuell.md
   ```

2. Ausgabe kopieren.
3. Auf GitHub die Datei öffnen, z. B. `daten/EXA01/komponenten.md`, *Bearbeiten* (Stift),
   gesamten Inhalt markieren (Strg+A), Ausgabe einfügen, *Commit changes*.
   Die Ansicht hat neben jeder Tabelle einen Link „bearbeiten“, der direkt dorthin führt.
4. In der Ansicht *Neu laden* (bei GitHub Pages erscheint der neue Stand nach etwa einer Minute).

Text außerhalb der Tabelle (z. B. eine Zeile `> Stand 08.12.2026`) wird in der Ansicht als
Notiz über der Tabelle angezeigt.

## Neues System

1. Name in `daten/systeme.txt` eintragen (gleich wie `SYSTEM_NAME` in `inventory.conf`).
2. Ordner `daten/<NAME>/` mit den vier Dateien anlegen (Inhalt = Skriptausgabe).
3. Rack, HE usw. in den Dateien unter `daten/manuell/` ergänzen.

## Regeln für die Tabellen

- Die Ansicht erkennt Tabellen an den **Spaltenüberschriften**; diese nicht umbenennen.
  Zusätzliche Spalten sind erlaubt.
- Tabellen werden über einen Schlüssel zusammengeführt: Hostname, Cluster,
  DB Unique Name, System bzw. Rack. Stehen für denselben Schlüssel Werte in mehreren
  Tabellen, gilt der nicht leere Wert aus der später geladenen Datei; die manuellen Dateien
  werden zuletzt geladen und können gelesene Werte übersteuern.
- Links in Markdown-Form: `[Serverblatt](https://confluence.firma.example/…)`.
- Ein senkrechter Strich im Text wird als `\|` geschrieben.
- Höheneinheiten (HE) als `17` oder `2-3`; `0` für Geräte ohne HE (PDUs).
- Virtuelle Maschinen (KVM): Typ `KVM Guest`, Spalte `Host` = Hostname des physischen DB-Servers.
  VMs haben keine HE; in der Rack-Ansicht wird ihr Host hervorgehoben. Cluster-Knoten sind dann
  die VM-Namen (z. B. `exa01vm01clu01`).
- Weitere erkannte Typen: `ZFS Controller`, `Disk Shelf` (Storage), `RoCE Switch`, `Mgmt Switch`, `PDU`.

## Vorlagen für die manuellen Dateien

`daten/manuell/racks.md`
```
| Rack | Serverraum | Reihe | Position | Höhe (HE) | Stromversorgung | Beschreibung | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- |
```

`daten/manuell/systeme.md`
```
| System | Rolle | Dokumentation |
| --- | --- | --- |
```

`daten/manuell/komponenten.md`
```
| Hostname | Typ | System | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

`daten/manuell/datenbanken.md`
```
| DB Unique Name | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- |
```

## Inventarskripte

Siehe Hilfe der Skripte (`-h`). In `inventory.conf` `FORMAT="md"` setzen, dann ist
`-f md` nicht nötig. Die echte `inventory.conf` und der Ordner `ausgabe/` gehören nicht ins
Repository (siehe `.gitignore`).
