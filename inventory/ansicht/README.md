# Infrastrukturkarte EXA und ODA

> Automatisch erzeugt aus `daten/` (GitHub Actions). Nicht von Hand bearbeiten: Änderungen gehören in die Dateien unter `daten/`.

> **Fehlende Dateien:** `daten/EXA02/systeme.md`, `daten/EXA02/komponenten.md`, `daten/EXA02/cluster.md`, `daten/EXA02/datenbanken.md`, `daten/EXA03/systeme.md`, `daten/EXA03/komponenten.md`, `daten/EXA03/cluster.md`, `daten/EXA03/datenbanken.md`, `daten/EXA04/systeme.md`, `daten/EXA04/komponenten.md`, `daten/EXA04/cluster.md`, `daten/EXA04/datenbanken.md`, `daten/EXA05/systeme.md`, `daten/EXA05/komponenten.md`, `daten/EXA05/cluster.md`, `daten/EXA05/datenbanken.md`, `daten/EXA06/systeme.md`, `daten/EXA06/komponenten.md`, `daten/EXA06/cluster.md`, `daten/EXA06/datenbanken.md`, `daten/EXA07/systeme.md`, `daten/EXA07/komponenten.md`, `daten/EXA07/cluster.md`, `daten/EXA07/datenbanken.md`, `daten/ODA01/systeme.md`, `daten/ODA01/komponenten.md`, `daten/ODA01/cluster.md`, `daten/ODA01/datenbanken.md`, `daten/ODA02/systeme.md`, `daten/ODA02/komponenten.md`, `daten/ODA02/cluster.md`, `daten/ODA02/datenbanken.md`, `daten/manuell/racks.md`, `daten/manuell/systeme.md`, `daten/manuell/komponenten.md`, `daten/manuell/datenbanken.md`

| Systeme | DB-Server | CPU-Kerne | RAM | VMs | Datenbanken | davon PROD | Daten |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 TB | 4 | 3 | 0 | 20,1 TB |

[Rack-Ansicht](#rack-ansicht) · [Raumplan](#raumplan) · [Systeme](#systeme) · [Datenbanken](#datenbanken) · [Data Guard](#data-guard)

## Rack-Ansicht

Frontansicht aller Racks je Serverraum. Gerätenamen führen zur Systemseite, Rack-Namen zur Rack-Seite. `┃` = weitere HE desselben Geräts, `·` = frei.

## Raumplan

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Systeme

| System | Modell | Rolle | Racks | DB-Server | Cells | VMs | Cluster | Datenbanken |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [EXA01](systeme/EXA01.md) | Oracle Exadata X11M, Quarter Rack HC (KVM) |  |  | 0 | 0 | 4 | 2 | 3 |
| [EXA02](systeme/EXA02.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [EXA03](systeme/EXA03.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [EXA04](systeme/EXA04.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [EXA05](systeme/EXA05.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [EXA06](systeme/EXA06.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [EXA07](systeme/EXA07.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [ODA01](systeme/ODA01.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |
| [ODA02](systeme/ODA02.md) |  |  |  | 0 | 0 | 0 | 0 | 0 |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Datenbanken

| DB Unique Name | Typ | Version | Rolle | Umgebung | System | Cluster | Größe | Data Guard |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- |
| [ERPDEV](systeme/EXA01.md#db-erpdev) | Single Instance | 23.6 | Primary |  | [EXA01](systeme/EXA01.md) | exa01clu02 | 1,4 TB |  |
| [ERPPRD](systeme/EXA01.md#db-erpprd) | RAC | 19.25 | Primary |  | [EXA01](systeme/EXA01.md) | exa01clu01 | 12,6 TB |  |
| [ERPTST](systeme/EXA01.md#db-erptst) | RAC | 19.25 | Primary |  | [EXA01](systeme/EXA01.md) | exa01clu02 | 6,1 TB |  |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Data Guard

Keine Primary/Standby-Paare gefunden.

