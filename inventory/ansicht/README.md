# Infrastrukturkarte EXA und ODA

> Automatisch erzeugt aus `daten/` (GitHub Actions). Nicht von Hand bearbeiten: Änderungen gehören in die Dateien unter `daten/`.

| Systeme | DB-Server | CPU-Kerne | RAM | VMs | Datenbanken | davon PROD | Daten |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 26 | 4.064 | 33,8 TB | 9 | 23 | 15 | 442,2 TB |

[Rack-Ansicht](#rack-ansicht) · [Raumplan](#raumplan) · [Systeme](#systeme) · [Datenbanken](#datenbanken) · [Data Guard](#data-guard)

## Rack-Ansicht

Frontansicht aller Racks je Serverraum. Klick auf ein Rack öffnet seine Seite mit allen Geräten und Links.

![Legende](bilder/legende.svg)

### DC1 Raum A

<p><a href='racks/DC1-A03.md'><img src='bilder/DC1-A03.svg' width='150' alt='Rack DC1-A03'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC1-A04.md'><img src='bilder/DC1-A04.svg' width='150' alt='Rack DC1-A04'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC1-A05.md'><img src='bilder/DC1-A05.svg' width='150' alt='Rack DC1-A05'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC1-A06.md'><img src='bilder/DC1-A06.svg' width='150' alt='Rack DC1-A06'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC1-B03.md'><img src='bilder/DC1-B03.svg' width='150' alt='Rack DC1-B03'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC1-B05.md'><img src='bilder/DC1-B05.svg' width='150' alt='Rack DC1-B05'></a></p>

<details><summary>Als Tabelle (eine Zeile je HE, mit Links zu den Geräten)</summary>

| HE | [DC1-A03](racks/DC1-A03.md)<br>Exadata EXA01 | [DC1-A04](racks/DC1-A04.md)<br>Exadata EXA02 | [DC1-A05](racks/DC1-A05.md)<br>Exadata EXA03 | [DC1-A06](racks/DC1-A06.md)<br>ZFS Storage für EXA03 | [DC1-B03](racks/DC1-B03.md)<br>Exadata EXA06 | [DC1-B05](racks/DC1-B05.md)<br>ODA01 (Test/Entwicklung) |
| ---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 41–42 | · | · | · | · | · | · |
| **40** |  |  | [exa03dbadm08](systeme/EXA03.md#exa03dbadm08)<sub> DB</sub> |  |  |  |
| **39** |  |  | [exa03dbadm07](systeme/EXA03.md#exa03dbadm07)<sub> DB</sub> |  |  |  |
| **38** |  |  | [exa03dbadm06](systeme/EXA03.md#exa03dbadm06)<sub> DB</sub> |  |  |  |
| **37** |  |  | [exa03dbadm05](systeme/EXA03.md#exa03dbadm05)<sub> DB</sub> |  |  |  |
| **36** |  |  | [exa03dbadm04](systeme/EXA03.md#exa03dbadm04)<sub> DB</sub> |  |  |  |
| **35** |  |  | [exa03dbadm03](systeme/EXA03.md#exa03dbadm03)<sub> DB</sub> |  |  |  |
| **34** |  |  | [exa03dbadm02](systeme/EXA03.md#exa03dbadm02)<sub> DB</sub> |  |  |  |
| **33** |  |  | [exa03dbadm01](systeme/EXA03.md#exa03dbadm01)<sub> DB</sub> |  |  |  |
| **32** |  |  | [exa03celadm14](systeme/EXA03.md#exa03celadm14)<sub> Cell</sub> |  |  |  |
| **31** |  |  | ┃ |  |  |  |
| **30** |  |  | [exa03celadm13](systeme/EXA03.md#exa03celadm13)<sub> Cell</sub> |  |  |  |
| **29** |  |  | ┃ |  |  |  |
| **28** |  |  | [exa03celadm12](systeme/EXA03.md#exa03celadm12)<sub> Cell</sub> |  |  |  |
| **27** |  |  | ┃ |  |  |  |
| **26** |  |  | [exa03celadm11](systeme/EXA03.md#exa03celadm11)<sub> Cell</sub> |  |  |  |
| **25** |  |  | ┃ |  |  |  |
| **24** |  |  | [exa03celadm10](systeme/EXA03.md#exa03celadm10)<sub> Cell</sub> |  |  |  |
| **23** |  |  | ┃ | [exa03zfs02](systeme/EXA03.md#exa03zfs02)<sub> ZFS</sub> |  |  |
| **22** | [exa01sw-roceb](systeme/EXA01.md#exa01sw-roceb)<sub> RoCE</sub> | [exa02sw-roceb](systeme/EXA02.md#exa02sw-roceb)<sub> RoCE</sub> | [exa03sw-roceb](systeme/EXA03.md#exa03sw-roceb)<sub> RoCE</sub> | ┃ | [exa06sw-roceb](systeme/EXA06.md#exa06sw-roceb)<sub> RoCE</sub> |  |
| **21** | [exa01sw-adm](systeme/EXA01.md#exa01sw-adm)<sub> Mgmt</sub> | [exa02sw-adm](systeme/EXA02.md#exa02sw-adm)<sub> Mgmt</sub> | [exa03sw-adm](systeme/EXA03.md#exa03sw-adm)<sub> Mgmt</sub> | [exa03zfs01](systeme/EXA03.md#exa03zfs01)<sub> ZFS</sub> | [exa06sw-adm](systeme/EXA06.md#exa06sw-adm)<sub> Mgmt</sub> |  |
| **20** | [exa01sw-rocea](systeme/EXA01.md#exa01sw-rocea)<sub> RoCE</sub> | [exa02sw-rocea](systeme/EXA02.md#exa02sw-rocea)<sub> RoCE</sub> | [exa03sw-rocea](systeme/EXA03.md#exa03sw-rocea)<sub> RoCE</sub> | ┃ | [exa06sw-rocea](systeme/EXA06.md#exa06sw-rocea)<sub> RoCE</sub> |  |
| **19** |  | [exa02dbadm04](systeme/EXA02.md#exa02dbadm04)<sub> DB</sub> | [exa03celadm09](systeme/EXA03.md#exa03celadm09)<sub> Cell</sub> |  |  |  |
| **18** |  | [exa02dbadm03](systeme/EXA02.md#exa02dbadm03)<sub> DB</sub> | ┃ |  | [exa06dbadm03](systeme/EXA06.md#exa06dbadm03)<sub> DB</sub> |  |
| **17** | [exa01dbadm02](systeme/EXA01.md#exa01dbadm02)<sub> DB</sub> | [exa02dbadm02](systeme/EXA02.md#exa02dbadm02)<sub> DB</sub> | [exa03celadm08](systeme/EXA03.md#exa03celadm08)<sub> Cell</sub> | [exa03zfs-shelf04](systeme/EXA03.md#exa03zfs-shelf04)<sub> Shelf</sub> | [exa06dbadm02](systeme/EXA06.md#exa06dbadm02)<sub> DB</sub> |  |
| **16** | [exa01dbadm01](systeme/EXA01.md#exa01dbadm01)<sub> DB</sub> | [exa02dbadm01](systeme/EXA02.md#exa02dbadm01)<sub> DB</sub> | ┃ | ┃ | [exa06dbadm01](systeme/EXA06.md#exa06dbadm01)<sub> DB</sub> |  |
| **15** |  | [exa02celadm07](systeme/EXA02.md#exa02celadm07)<sub> Cell</sub> | [exa03celadm07](systeme/EXA03.md#exa03celadm07)<sub> Cell</sub> | ┃ |  | [oda01n1](systeme/ODA01.md#oda01n1)<sub> ODA</sub> |
| **14** |  | ┃ | ┃ | ┃ |  | ┃ |
| **13** |  | [exa02celadm06](systeme/EXA02.md#exa02celadm06)<sub> Cell</sub> | [exa03celadm06](systeme/EXA03.md#exa03celadm06)<sub> Cell</sub> | [exa03zfs-shelf03](systeme/EXA03.md#exa03zfs-shelf03)<sub> Shelf</sub> |  | [oda01n0](systeme/ODA01.md#oda01n0)<sub> ODA</sub> |
| **12** |  | ┃ | ┃ | ┃ |  | ┃ |
| **11** |  | [exa02celadm05](systeme/EXA02.md#exa02celadm05)<sub> Cell</sub> | [exa03celadm05](systeme/EXA03.md#exa03celadm05)<sub> Cell</sub> | ┃ |  | [oda01-shelf](systeme/ODA01.md#oda01-shelf)<sub> Shelf</sub> |
| **10** |  | ┃ | ┃ | ┃ |  | ┃ |
| **9** |  | [exa02celadm04](systeme/EXA02.md#exa02celadm04)<sub> Cell</sub> | [exa03celadm04](systeme/EXA03.md#exa03celadm04)<sub> Cell</sub> | [exa03zfs-shelf02](systeme/EXA03.md#exa03zfs-shelf02)<sub> Shelf</sub> |  |  |
| **8** |  | ┃ | ┃ | ┃ |  |  |
| **7** | [exa01celadm03](systeme/EXA01.md#exa01celadm03)<sub> Cell</sub> | [exa02celadm03](systeme/EXA02.md#exa02celadm03)<sub> Cell</sub> | [exa03celadm03](systeme/EXA03.md#exa03celadm03)<sub> Cell</sub> | ┃ | [exa06celadm03](systeme/EXA06.md#exa06celadm03)<sub> Cell</sub> |  |
| **6** | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| **5** | [exa01celadm02](systeme/EXA01.md#exa01celadm02)<sub> Cell</sub> | [exa02celadm02](systeme/EXA02.md#exa02celadm02)<sub> Cell</sub> | [exa03celadm02](systeme/EXA03.md#exa03celadm02)<sub> Cell</sub> | [exa03zfs-shelf01](systeme/EXA03.md#exa03zfs-shelf01)<sub> Shelf</sub> | [exa06celadm02](systeme/EXA06.md#exa06celadm02)<sub> Cell</sub> |  |
| **4** | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| **3** | [exa01celadm01](systeme/EXA01.md#exa01celadm01)<sub> Cell</sub> | [exa02celadm01](systeme/EXA02.md#exa02celadm01)<sub> Cell</sub> | [exa03celadm01](systeme/EXA03.md#exa03celadm01)<sub> Cell</sub> | ┃ | [exa06celadm01](systeme/EXA06.md#exa06celadm01)<sub> Cell</sub> |  |
| **2** | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| 1 | · | · | · | · | · | · |
| 0 | exa01-pdua, exa01-pdub<sub> PDU</sub> | exa02-pdua, exa02-pdub<sub> PDU</sub> | exa03-pdua, exa03-pdub<sub> PDU</sub> |  | exa06-pdua, exa06-pdub<sub> PDU</sub> |  |

</details>

### DC2 Raum 1

<p><a href='racks/DC2-B02.md'><img src='bilder/DC2-B02.svg' width='150' alt='Rack DC2-B02'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC2-B03.md'><img src='bilder/DC2-B03.svg' width='150' alt='Rack DC2-B03'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC2-A04.md'><img src='bilder/DC2-A04.svg' width='150' alt='Rack DC2-A04'></a>&nbsp;&nbsp;&nbsp;<a href='racks/DC2-B06.md'><img src='bilder/DC2-B06.svg' width='150' alt='Rack DC2-B06'></a></p>

<details><summary>Als Tabelle (eine Zeile je HE, mit Links zu den Geräten)</summary>

| HE | [DC2-B02](racks/DC2-B02.md)<br>Exadata EXA04 | [DC2-B03](racks/DC2-B03.md)<br>Exadata EXA05 | [DC2-A04](racks/DC2-A04.md)<br>Exadata EXA07 | [DC2-B06](racks/DC2-B06.md)<br>ODA02 |
| ---: | :---: | :---: | :---: | :---: |
| 32–42 | · | · | · | · |
| **31** |  |  | [exa07zfs-shelf02](systeme/EXA07.md#exa07zfs-shelf02)<sub> Shelf</sub> |  |
| **30** |  |  | ┃ |  |
| **29** |  |  | [exa07zfs-shelf01](systeme/EXA07.md#exa07zfs-shelf01)<sub> Shelf</sub> |  |
| **28** |  |  | ┃ |  |
| **27** |  |  | [exa07zfs02](systeme/EXA07.md#exa07zfs02)<sub> ZFS</sub> |  |
| **26** |  |  | ┃ |  |
| **25** |  |  | [exa07zfs01](systeme/EXA07.md#exa07zfs01)<sub> ZFS</sub> |  |
| **24** |  |  | ┃ |  |
| 23 | · | · | · | · |
| **22** | [exa04sw-roceb](systeme/EXA04.md#exa04sw-roceb)<sub> RoCE</sub> | [exa05sw-roceb](systeme/EXA05.md#exa05sw-roceb)<sub> RoCE</sub> | [exa07sw-roceb](systeme/EXA07.md#exa07sw-roceb)<sub> RoCE</sub> |  |
| **21** | [exa04sw-adm](systeme/EXA04.md#exa04sw-adm)<sub> Mgmt</sub> | [exa05sw-adm](systeme/EXA05.md#exa05sw-adm)<sub> Mgmt</sub> | [exa07sw-adm](systeme/EXA07.md#exa07sw-adm)<sub> Mgmt</sub> | [oda02](systeme/ODA02.md#oda02)<sub> ODA</sub> |
| **20** | [exa04sw-rocea](systeme/EXA04.md#exa04sw-rocea)<sub> RoCE</sub> | [exa05sw-rocea](systeme/EXA05.md#exa05sw-rocea)<sub> RoCE</sub> | [exa07sw-rocea](systeme/EXA07.md#exa07sw-rocea)<sub> RoCE</sub> | ┃ |
| 18–19 | · | · | · | · |
| **17** | [exa04dbadm02](systeme/EXA04.md#exa04dbadm02)<sub> DB</sub> | [exa05dbadm02](systeme/EXA05.md#exa05dbadm02)<sub> DB</sub> | [exa07dbadm02](systeme/EXA07.md#exa07dbadm02)<sub> DB</sub> |  |
| **16** | [exa04dbadm01](systeme/EXA04.md#exa04dbadm01)<sub> DB</sub> | [exa05dbadm01](systeme/EXA05.md#exa05dbadm01)<sub> DB</sub> | [exa07dbadm01](systeme/EXA07.md#exa07dbadm01)<sub> DB</sub> |  |
| 12–15 | · | · | · | · |
| **11** |  | [exa05celadm05](systeme/EXA05.md#exa05celadm05)<sub> Cell</sub> |  |  |
| **10** |  | ┃ |  |  |
| **9** |  | [exa05celadm04](systeme/EXA05.md#exa05celadm04)<sub> Cell</sub> |  |  |
| **8** |  | ┃ |  |  |
| **7** | [exa04celadm03](systeme/EXA04.md#exa04celadm03)<sub> Cell</sub> | [exa05celadm03](systeme/EXA05.md#exa05celadm03)<sub> Cell</sub> | [exa07celadm03](systeme/EXA07.md#exa07celadm03)<sub> Cell</sub> |  |
| **6** | ┃ | ┃ | ┃ |  |
| **5** | [exa04celadm02](systeme/EXA04.md#exa04celadm02)<sub> Cell</sub> | [exa05celadm02](systeme/EXA05.md#exa05celadm02)<sub> Cell</sub> | [exa07celadm02](systeme/EXA07.md#exa07celadm02)<sub> Cell</sub> |  |
| **4** | ┃ | ┃ | ┃ |  |
| **3** | [exa04celadm01](systeme/EXA04.md#exa04celadm01)<sub> Cell</sub> | [exa05celadm01](systeme/EXA05.md#exa05celadm01)<sub> Cell</sub> | [exa07celadm01](systeme/EXA07.md#exa07celadm01)<sub> Cell</sub> |  |
| **2** | ┃ | ┃ | ┃ |  |
| 1 | · | · | · | · |
| 0 | exa04-pdua, exa04-pdub<sub> PDU</sub> | exa05-pdua, exa05-pdub<sub> PDU</sub> | exa07-pdua, exa07-pdub<sub> PDU</sub> |  |

</details>

## Raumplan

### Grundriss DC1 Raum A

| Reihe | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | · | · | [**DC1-A03**](racks/DC1-A03.md)<br>Exadata EXA01 | [**DC1-A04**](racks/DC1-A04.md)<br>Exadata EXA02 | [**DC1-A05**](racks/DC1-A05.md)<br>Exadata EXA03 | [**DC1-A06**](racks/DC1-A06.md)<br>ZFS Storage für EXA03 | · | · |
|  | <sub>Kaltgang</sub> |  |  |  |  |  |  |  |
| **B** | · | · | [**DC1-B03**](racks/DC1-B03.md)<br>Exadata EXA06 | · | [**DC1-B05**](racks/DC1-B05.md)<br>ODA01 (Test/Entwicklung) | · | · | · |
|  | <sub>Warmgang</sub> |  |  |  |  |  |  |  |
| **C** | · | · | · | · | · | · | · | · |

### Grundriss DC2 Raum 1

| Reihe | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | · | · | · | [**DC2-A04**](racks/DC2-A04.md)<br>Exadata EXA07 | · | · | · | · |
|  | <sub>Kaltgang</sub> |  |  |  |  |  |  |  |
| **B** | · | [**DC2-B02**](racks/DC2-B02.md)<br>Exadata EXA04 | [**DC2-B03**](racks/DC2-B03.md)<br>Exadata EXA05 | · | · | [**DC2-B06**](racks/DC2-B06.md)<br>ODA02 | · | · |
|  | <sub>Warmgang</sub> |  |  |  |  |  |  |  |
| **C** | · | · | · | · | · | · | · | · |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Systeme

| System | Modell | Rolle | Racks | DB-Server | Cells | VMs | Cluster | Datenbanken |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [EXA01](systeme/EXA01.md) | Oracle Exadata X11M, Quarter Rack HC (KVM) | ERP-Konsolidierung, virtualisiert (2 VM-Cluster) | [DC1-A03](racks/DC1-A03.md) | 2 | 3 | 4 | 2 | 3 |
| [EXA02](systeme/EXA02.md) | Oracle Exadata X11M, Half Rack HC | Produktion Finanzen, HR, CRM (Primary-Standort) | [DC1-A04](racks/DC1-A04.md) | 4 | 7 | 0 | 1 | 3 |
| [EXA03](systeme/EXA03.md) | Oracle Exadata X10M, Full Rack HC + ZFS ZS9-2 | Data Warehouse und Billing; ZFS als Backup-Ziel | [DC1-A05](racks/DC1-A05.md), [DC1-A06](racks/DC1-A06.md) | 8 | 14 | 0 | 1 | 4 |
| [EXA04](systeme/EXA04.md) | Oracle Exadata X9M-2, Eighth Rack HC | Disaster Recovery für Finanzen und HR | [DC2-B02](racks/DC2-B02.md) | 2 | 3 | 0 | 1 | 2 |
| [EXA05](systeme/EXA05.md) | Oracle Exadata X8M-2, Elastic (2 DB-Server, 5 Storage Cells) | Disaster Recovery für CRM und Billing | [DC2-B03](racks/DC2-B03.md) | 2 | 5 | 0 | 1 | 2 |
| [EXA06](systeme/EXA06.md) | Oracle Exadata X11M, Elastic EF (3 DB-Server, 3 EF Cells, KVM) | Zahlungsverkehr, latenzkritisch, virtualisiert | [DC1-B03](racks/DC1-B03.md) | 3 | 3 | 5 | 2 | 2 |
| [EXA07](systeme/EXA07.md) | Oracle Exadata X10M, Quarter Rack HC + ZFS ZS9-2 MR im Rack | Entwicklung und Test; ZFS für Snapshots und Klone | [DC2-A04](racks/DC2-A04.md) | 2 | 3 | 0 | 1 | 3 |
| [ODA01](systeme/ODA01.md) | Oracle Database Appliance X11-HA | Test- und Entwicklungsdatenbanken | [DC1-B05](racks/DC1-B05.md) | 2 | 0 | 0 | 1 | 3 |
| [ODA02](systeme/ODA02.md) | Oracle Database Appliance X11-L | Kleinere Fachanwendungen | [DC2-B06](racks/DC2-B06.md) | 1 | 0 | 0 | 1 | 1 |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Datenbanken

| DB Unique Name | Typ | Version | Rolle | Umgebung | System | Cluster | Größe | Data Guard |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- |
| [ANAPRD](systeme/EXA03.md#db-anaprd) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | exa03clu01 | 33,5 TB |  |
| [BILLPRD_DC1](systeme/EXA03.md#db-billprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA03](systeme/EXA03.md) | exa03clu01 | 24,3 TB | Primary → BILLPRD_DC2 |
| [BILLPRD_DC2](systeme/EXA05.md#db-billprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA05](systeme/EXA05.md) | exa05clu01 | 24,3 TB | Physical Standby ← BILLPRD_DC1 |
| [CRMPRD_DC1](systeme/EXA02.md#db-crmprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | exa02clu01 | 7,8 TB | Primary → CRMPRD_DC2 |
| [CRMPRD_DC2](systeme/EXA05.md#db-crmprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA05](systeme/EXA05.md) | exa05clu01 | 7,8 TB | Physical Standby ← CRMPRD_DC1 |
| [DWHPRD_DC1](systeme/EXA03.md#db-dwhprd_dc1) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | exa03clu01 | 186,0 TB |  |
| [ERPPRD](systeme/EXA01.md#db-erpprd) | RAC | 19.25 | Primary | PROD | [EXA01](systeme/EXA01.md) | exa01clu01 | 12,6 TB |  |
| [FACHPRD](systeme/ODA02.md#db-fachprd) | Single Instance | 19.25 | Primary | PROD | [ODA02](systeme/ODA02.md) | oda02-has | 3,6 TB |  |
| [FINPRD_DC1](systeme/EXA02.md#db-finprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | exa02clu01 | 18,4 TB | Primary → FINPRD_DC2 |
| [FINPRD_DC2](systeme/EXA04.md#db-finprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA04](systeme/EXA04.md) | exa04clu01 | 18,4 TB | Physical Standby ← FINPRD_DC1 |
| [HRPRD_DC1](systeme/EXA02.md#db-hrprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | exa02clu01 | 2,1 TB | Primary → HRPRD_DC2 |
| [HRPRD_DC2](systeme/EXA04.md#db-hrprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA04](systeme/EXA04.md) | exa04clu01 | 2,1 TB | Physical Standby ← HRPRD_DC1 |
| [LOGPRD](systeme/EXA03.md#db-logprd) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | exa03clu01 | 61,7 TB |  |
| [PAYPRD](systeme/EXA06.md#db-payprd) | RAC | 23.6 | Primary | PROD | [EXA06](systeme/EXA06.md) | exa06clu01 | 9,2 TB |  |
| [QADB](systeme/EXA07.md#db-qadb) | Single Instance | 19.25 | Primary | PROD | [EXA07](systeme/EXA07.md) | exa07clu01 | 2,2 TB |  |
| [APPDEV](systeme/EXA07.md#db-appdev) | RAC | 23.6 | Primary | DEV | [EXA07](systeme/EXA07.md) | exa07clu01 | 4,2 TB |  |
| [APPTST](systeme/EXA07.md#db-apptst) | RAC | 19.25 | Primary | TEST | [EXA07](systeme/EXA07.md) | exa07clu01 | 5,0 TB |  |
| [CRMTST](systeme/ODA01.md#db-crmtst) | RAC One Node | 19.25 | Primary | TEST | [ODA01](systeme/ODA01.md) | oda01-clu | 3,2 TB |  |
| [DEVCDB](systeme/ODA01.md#db-devcdb) | Single Instance | 19.25 | Primary | DEV | [ODA01](systeme/ODA01.md) | oda01-clu | 0,8 TB |  |
| [ERPDEV](systeme/EXA01.md#db-erpdev) | Single Instance | 23.6 | Primary | DEV | [EXA01](systeme/EXA01.md) | exa01clu02 | 1,4 TB |  |
| [ERPTST](systeme/EXA01.md#db-erptst) | RAC | 19.25 | Primary | TEST | [EXA01](systeme/EXA01.md) | exa01clu02 | 6,1 TB |  |
| [FINTST](systeme/ODA01.md#db-fintst) | RAC | 19.25 | Primary | TEST | [ODA01](systeme/ODA01.md) | oda01-clu | 4,5 TB |  |
| [PAYTST](systeme/EXA06.md#db-paytst) | RAC | 23.6 | Primary | TEST | [EXA06](systeme/EXA06.md) | exa06clu02 | 3,0 TB |  |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Data Guard

```mermaid
flowchart LR
  D1[("FINPRD_DC1<br/>EXA02 · exa02clu01")]
  D2[("FINPRD_DC2<br/>EXA04 · exa04clu01")]
  D1 == Redo ==> D2
  D3[("HRPRD_DC1<br/>EXA02 · exa02clu01")]
  D4[("HRPRD_DC2<br/>EXA04 · exa04clu01")]
  D3 == Redo ==> D4
  D5[("CRMPRD_DC1<br/>EXA02 · exa02clu01")]
  D6[("CRMPRD_DC2<br/>EXA05 · exa05clu01")]
  D5 == Redo ==> D6
  D7[("BILLPRD_DC1<br/>EXA03 · exa03clu01")]
  D8[("BILLPRD_DC2<br/>EXA05 · exa05clu01")]
  D7 == Redo ==> D8
```

