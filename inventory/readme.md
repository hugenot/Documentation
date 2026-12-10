# Infrastrukturkarte EXA und ODA

**➜ [Zur Ansicht: Rack-Ansicht, Raumplan, Systeme, Datenbanken](ansicht/README.md)**

Dokumentation der Exadata- und ODA-Systeme. Die Daten liegen als Markdown-Tabellen im
Ordner `daten/`; sie werden mit den Inventarskripten auf den Systemen erzeugt und hier
hochgeladen. Daraus erzeugt eine GitHub Action automatisch die Ansicht in `ansicht/`.

## Aufbau

```
readme.md                      diese Seite
daten/                         alle Datendateien, flach in einem Ordner
  EXA01_systeme.md               von inv_alle.sh erzeugt:  <SYSTEM>_<tabelle>[_<cluster>].md
  EXA01_komponenten.md
  EXA01_standort.md              (Rack-Positionen aus OEDA, inkl. Switches und PDUs)
  EXA01_vms.md                   (optional, VMs auf KVM-Hosts)
  EXA01_cluster_exa01clu01.md
  EXA01_datenbanken_exa01clu01.md
  …
  manuell_racks.md               von Hand gepflegt (für alle Systeme)
  manuell_systeme.md
  manuell_komponenten.md
  manuell_datenbanken.md
ansicht/                       automatisch erzeugt – nicht von Hand bearbeiten
erzeuge_ansicht.py             erzeugt ansicht/ aus daten/
index.html                     interaktive Ansicht (optional, siehe unten)
```

Die Workflow-Datei liegt im Hauptverzeichnis des Repositorys unter
`.github/workflows/ansicht.yml`.

Die mitgelieferten Dateien in `daten/` enthalten **fiktive Testdaten** im Namensschema `fi<Serverraum><Rack>…` (7 Exadata-Systeme
X8M bis X11M in verschiedenen Größen, zwei mit KVM, zwei mit ZFS Storage, Data Guard
zwischen DC1 und DC2, dazu 2 ODA).

## Daten aktualisieren

1. Auf dem System als root:

   ```bash
   bash /dba/skripte/inventory/inv_alle.sh
   ```

   - Bare Metal / ODA: einmal auf einem Knoten.
   - Exadata mit KVM: einmal auf einem KVM-Host (…dbadm01) und einmal auf einer VM je VM-Cluster.

   Die fertigen Dateien liegen danach in `/dba/skripte/inventory/ausgabe/github/`.
2. Dateien auf den PC holen (z. B. WinSCP) und auf GitHub im Ordner `daten/`
   *Add file → Upload files* → Dateien hineinziehen → *Commit changes*.
   Gleichnamige Dateien werden ersetzt.
3. Nach etwa einer Minute ist `ansicht/` aktualisiert (Reiter *Actions* zeigt den Lauf).

Der Dateiname sagt nur, welche alte Datei ersetzt wird. Welche Tabelle in einer Datei steht,
erkennt der Generator an den Spaltenüberschriften; System und Cluster stehen in den Tabellen
selbst. Ein neues System braucht daher nichts weiter als seine hochgeladenen Dateien.
Ein System entfernen: seine Dateien in `daten/` löschen.

## Namensregel: Standort aus dem Hostnamen

Jeder Hostname beginnt mit **2 Buchstaben Firma + 1 Ziffer Serverraum + 1 Ziffer Rack**:

| Name | Firma | Serverraum | Rack |
| --- | --- | --- | --- |
| `fi12c01` | FI | Serverraum 1 | `fi12` (2. Rack von FI in Serverraum 1) |
| `fi26n01` | FI | Serverraum 2 | `fi26` (6. Rack von FI in Serverraum 2) |

Daraus setzt der Generator automatisch, wenn es in den Tabellen fehlt:

- **Rack** = die ersten vier Zeichen (`fi12`), **Serverraum** = „Serverraum 1“,
  im Raumplan **Reihe** = Firma (`FI`) und **Position** = Rack-Nummer (2)
- **Typ** aus dem Rest des Namens: `n01` DB Server · `n01v01` KVM Guest · `c01` Storage Cell ·
  `sw-roce…` RoCE Switch · `sw-ib…` InfiniBand Switch · `sw-adm…` Mgmt Switch ·
  `sw-tor…` ToR Switch · `zfs01` ZFS Controller · `zfs-shelf…`/`shelf…` Disk Shelf · `pdu…` PDU
- **Host einer VM**: `fi11n01v01` läuft auf `fi11n01`
- Racks und Serverräume entstehen von selbst, sobald ein Host darin vorkommt.

**Manuelle Einträge haben Vorrang.** Steht in `manuell_komponenten.md` ein anderes Rack oder ein
anderer Typ, gilt dieser (Ausnahmen von der Regel). Ebenso überschreiben `Serverraum`, `Reihe`,
`Position` in `manuell_racks.md` die abgeleiteten Werte (z. B. echte Raumnamen).

Die Regel steht am Anfang von `erzeuge_ansicht.py` (`NAMENSREGEL`, `SERVERRAUM_NAME`,
`TYP_REGELN`) und lässt sich dort anpassen.

## Manuelle Dateien

Was die Skripte nicht lesen können, steht in `daten/manuell_*.md`. Bei Exadata liefert
`inv_standort.sh` die Höheneinheiten, Switches und PDUs aus der OEDA-Konfiguration; dann ist
für die Hardware nichts manuell zu pflegen. Manuelle Werte haben Vorrang (Ausnahmen).
Geräte, deren Rack aus dem Namen folgt, für die aber noch keine HE eingetragen ist, stehen auf
der Rack-Seite unter „Im Rack, aber ohne HE-Angabe“ (im Bild rot: „ohne HE: n“).

`manuell_komponenten.md` – Server und Cells brauchen nur HE; Switches, PDUs, ZFS zusätzlich System und Modell
```
| Hostname | System | Modell | HE | Mgmt IP | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fi12n01 |  |  | 16 |  |  |  | [Serverblatt](https://…) |
| fi12c01 |  |  | 2-3 |  |  |  |  |
| fi12sw-adm01 | EXA02 | Cisco Nexus 9348GC-FX3 | 21 | 10.10.2.50 |  | Managementnetz |  |
| fi12pdu-a | EXA02 | PDU 22 kW | 0 | 10.10.2.61 |  | Stromkreis A |  |
```

`manuell_racks.md` – optional (Stromversorgung, Links, abweichender Serverraum)
```
| Rack | Serverraum | Stromversorgung | Beschreibung | Dokumentation |
| --- | --- | --- | --- | --- |
| fi12 |  | 2× 22 kW, PDU A/B |  | [Rack-Belegungsplan](https://…) |
```

`manuell_systeme.md`
```
| System | Rolle | Dokumentation |
| --- | --- | --- |
```

`manuell_datenbanken.md`
```
| DB Unique Name | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- |
```

## Regeln für die Tabellen

- Spaltenüberschriften nicht umbenennen; zusätzliche Spalten sind erlaubt.
- Schlüssel zum Zusammenführen: Hostname, Cluster, DB Unique Name, System, Rack.
- Links: `[Serverblatt](https://confluence.firma.example/…)`; ein `|` im Text als `\|`.
- HE als `17` oder `2-3`; `0` für Geräte ohne HE (PDUs).
- VMs: Typ `KVM Guest`, Spalte `Host` = physischer DB-Server; sie haben keine HE.
- Erkannte Typen: `DB Server`, `ODA Node`, `KVM Guest`, `Storage Cell`, `Storage Shelf`,
  `ZFS Controller`, `Disk Shelf`, `RoCE Switch`, `InfiniBand Switch`, `Mgmt Switch`, `ToR Switch`, `Switch`, `PDU`.
- Optional: `daten/systeme.txt` (ein Systemname pro Zeile) legt die Reihenfolge der Systeme fest;
  ohne die Datei werden sie alphabetisch sortiert.

## GitHub Action

Nach jedem Commit in `daten/` führt „Ansicht erzeugen“ `erzeuge_ansicht.py` aus und committet
`ansicht/`. Manuell starten: *Actions → Ansicht erzeugen → Run workflow*. Falls die Action
nicht committen darf: *Settings → Actions → General → Workflow permissions → Read and write
permissions*. Lokal: `python3 erzeuge_ansicht.py`.

## Interaktive Ansicht (index.html)

Optional, mit Klick auf Geräte, Suche und Detailbereich. Sie liest die Dateiliste
`ansicht/dateien.txt`, die der Generator schreibt. Lokal: Repository klonen, im Ordner
`python3 -m http.server 8000` starten, `http://localhost:8000` öffnen (Doppelklick auf
`index.html` genügt nicht). GitHub Pages wäre öffentlich im Internet erreichbar und ist für
echte Daten nur mit GitHub Enterprise Cloud (Zugriffsbeschränkung) geeignet.
