# Infrastrukturkarte EXA und ODA

> Automatisch erzeugt aus `daten/` (GitHub Actions). Nicht von Hand bearbeiten: Änderungen gehören in die Dateien unter `daten/`.

| Systeme | DB-Server | CPU-Kerne | RAM | VMs | Datenbanken | davon PROD | Daten |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 26 | 4.064 | 33,8 TB | 9 | 23 | 15 | 442,2 TB |

[Rack-Ansicht](#rack-ansicht) · [Raumplan](#raumplan) · [Systeme](#systeme) · [Datenbanken](#datenbanken) · [Data Guard](#data-guard)

## Rack-Ansicht

Frontansicht aller Racks je Serverraum. Klick auf ein Rack öffnet seine Seite mit allen Geräten und Links.

![Legende](bilder/legende.svg)

### Serverraum 1

<p><a href='racks/_fi12___2._Rack_von_FI_in_Serverraum_1_.md'><img src='bilder/_fi12___2._Rack_von_FI_in_Serverraum_1_.svg' width='150' alt='Rack `fi12` (2. Rack von FI in Serverraum 1)'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi11.md'><img src='bilder/fi11.svg' width='150' alt='Rack fi11'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi12.md'><img src='bilder/fi12.svg' width='150' alt='Rack fi12'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi13.md'><img src='bilder/fi13.svg' width='150' alt='Rack fi13'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi14.md'><img src='bilder/fi14.svg' width='150' alt='Rack fi14'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi15.md'><img src='bilder/fi15.svg' width='150' alt='Rack fi15'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi16.md'><img src='bilder/fi16.svg' width='150' alt='Rack fi16'></a></p>

<details><summary>Als Tabelle (eine Zeile je HE, mit Links zu den Geräten)</summary>

| HE | [`fi12` (2. Rack von FI in Serverraum 1)](racks/_fi12___2._Rack_von_FI_in_Serverraum_1_.md)<br> | [fi11](racks/fi11.md)<br>EXA01 | [fi12](racks/fi12.md)<br>EXA02 | [fi13](racks/fi13.md)<br>EXA03 | [fi14](racks/fi14.md)<br>EXA03 | [fi15](racks/fi15.md)<br>EXA06 | [fi16](racks/fi16.md)<br>ODA01 |
| ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 41–42 | · | · | · | · | · | · | · |
| **40** |  |  |  | [fi13n08](systeme/EXA03.md#fi13n08)<sub> DB</sub> |  |  |  |
| **39** |  |  |  | [fi13n07](systeme/EXA03.md#fi13n07)<sub> DB</sub> |  |  |  |
| **38** |  |  |  | [fi13n06](systeme/EXA03.md#fi13n06)<sub> DB</sub> |  |  |  |
| **37** |  |  |  | [fi13n05](systeme/EXA03.md#fi13n05)<sub> DB</sub> |  |  |  |
| **36** |  |  |  | [fi13n04](systeme/EXA03.md#fi13n04)<sub> DB</sub> |  |  |  |
| **35** |  |  |  | [fi13n03](systeme/EXA03.md#fi13n03)<sub> DB</sub> |  |  |  |
| **34** |  |  |  | [fi13n02](systeme/EXA03.md#fi13n02)<sub> DB</sub> |  |  |  |
| **33** |  |  |  | [fi13n01](systeme/EXA03.md#fi13n01)<sub> DB</sub> |  |  |  |
| **32** |  |  |  | [fi13c14](systeme/EXA03.md#fi13c14)<sub> Cell</sub> |  |  |  |
| **31** |  |  |  | ┃ |  |  |  |
| **30** |  |  |  | [fi13c13](systeme/EXA03.md#fi13c13)<sub> Cell</sub> |  |  |  |
| **29** |  |  |  | ┃ |  |  |  |
| **28** |  |  |  | [fi13c12](systeme/EXA03.md#fi13c12)<sub> Cell</sub> |  |  |  |
| **27** |  |  |  | ┃ |  |  |  |
| **26** |  |  |  | [fi13c11](systeme/EXA03.md#fi13c11)<sub> Cell</sub> |  |  |  |
| **25** |  |  |  | ┃ |  |  |  |
| **24** |  |  |  | [fi13c10](systeme/EXA03.md#fi13c10)<sub> Cell</sub> |  |  |  |
| **23** |  |  |  | ┃ | [fi14zfs02](systeme/EXA03.md#fi14zfs02)<sub> ZFS</sub> |  |  |
| **22** |  | [fi11sw-roceb01](systeme/EXA01.md#fi11sw-roceb01)<sub> RoCE</sub> | [fi12sw-roceb01](systeme/EXA02.md#fi12sw-roceb01)<sub> RoCE</sub> | [fi13sw-roceb01](systeme/EXA03.md#fi13sw-roceb01)<sub> RoCE</sub> | ┃ | [fi15sw-roceb01](systeme/EXA06.md#fi15sw-roceb01)<sub> RoCE</sub> |  |
| **21** |  | [fi11sw-adm01](systeme/EXA01.md#fi11sw-adm01)<sub> Mgmt</sub> | [fi12sw-adm01](systeme/EXA02.md#fi12sw-adm01)<sub> Mgmt</sub> | [fi13sw-adm01](systeme/EXA03.md#fi13sw-adm01)<sub> Mgmt</sub> | [fi14zfs01](systeme/EXA03.md#fi14zfs01)<sub> ZFS</sub> | [fi15sw-adm01](systeme/EXA06.md#fi15sw-adm01)<sub> Mgmt</sub> |  |
| **20** |  | [fi11sw-rocea01](systeme/EXA01.md#fi11sw-rocea01)<sub> RoCE</sub> | [fi12sw-rocea01](systeme/EXA02.md#fi12sw-rocea01)<sub> RoCE</sub> | [fi13sw-rocea01](systeme/EXA03.md#fi13sw-rocea01)<sub> RoCE</sub> | ┃ | [fi15sw-rocea01](systeme/EXA06.md#fi15sw-rocea01)<sub> RoCE</sub> |  |
| **19** |  |  | [fi12n04](systeme/EXA02.md#fi12n04)<sub> DB</sub> | [fi13c09](systeme/EXA03.md#fi13c09)<sub> Cell</sub> |  |  |  |
| **18** |  |  | [fi12n03](systeme/EXA02.md#fi12n03)<sub> DB</sub> | ┃ |  | [fi15n03](systeme/EXA06.md#fi15n03)<sub> DB</sub> |  |
| **17** |  | [fi11n02](systeme/EXA01.md#fi11n02)<sub> DB</sub> | [fi12n02](systeme/EXA02.md#fi12n02)<sub> DB</sub> | [fi13c08](systeme/EXA03.md#fi13c08)<sub> Cell</sub> | [fi14zfs-shelf04](systeme/EXA03.md#fi14zfs-shelf04)<sub> Shelf</sub> | [fi15n02](systeme/EXA06.md#fi15n02)<sub> DB</sub> |  |
| **16** |  | [fi11n01](systeme/EXA01.md#fi11n01)<sub> DB</sub> | [fi12n01](systeme/EXA02.md#fi12n01)<sub> DB</sub> | ┃ | ┃ | [fi15n01](systeme/EXA06.md#fi15n01)<sub> DB</sub> |  |
| **15** |  |  | [fi12c07](systeme/EXA02.md#fi12c07)<sub> Cell</sub> | [fi13c07](systeme/EXA03.md#fi13c07)<sub> Cell</sub> | ┃ |  | [fi16n02](systeme/ODA01.md#fi16n02)<sub> ODA</sub> |
| **14** |  |  | ┃ | ┃ | ┃ |  | ┃ |
| **13** |  |  | [fi12c06](systeme/EXA02.md#fi12c06)<sub> Cell</sub> | [fi13c06](systeme/EXA03.md#fi13c06)<sub> Cell</sub> | [fi14zfs-shelf03](systeme/EXA03.md#fi14zfs-shelf03)<sub> Shelf</sub> |  | [fi16n01](systeme/ODA01.md#fi16n01)<sub> ODA</sub> |
| **12** |  |  | ┃ | ┃ | ┃ |  | ┃ |
| **11** |  |  | [fi12c05](systeme/EXA02.md#fi12c05)<sub> Cell</sub> | [fi13c05](systeme/EXA03.md#fi13c05)<sub> Cell</sub> | ┃ |  | [fi16shelf01](systeme/ODA01.md#fi16shelf01)<sub> Shelf</sub> |
| **10** |  |  | ┃ | ┃ | ┃ |  | ┃ |
| **9** |  |  | [fi12c04](systeme/EXA02.md#fi12c04)<sub> Cell</sub> | [fi13c04](systeme/EXA03.md#fi13c04)<sub> Cell</sub> | [fi14zfs-shelf02](systeme/EXA03.md#fi14zfs-shelf02)<sub> Shelf</sub> |  |  |
| **8** |  |  | ┃ | ┃ | ┃ |  |  |
| **7** |  | [fi11c03](systeme/EXA01.md#fi11c03)<sub> Cell</sub> | [fi12c03](systeme/EXA02.md#fi12c03)<sub> Cell</sub> | [fi13c03](systeme/EXA03.md#fi13c03)<sub> Cell</sub> | ┃ | [fi15c03](systeme/EXA06.md#fi15c03)<sub> Cell</sub> |  |
| **6** |  | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| **5** |  | [fi11c02](systeme/EXA01.md#fi11c02)<sub> Cell</sub> | [fi12c02](systeme/EXA02.md#fi12c02)<sub> Cell</sub> | [fi13c02](systeme/EXA03.md#fi13c02)<sub> Cell</sub> | [fi14zfs-shelf01](systeme/EXA03.md#fi14zfs-shelf01)<sub> Shelf</sub> | [fi15c02](systeme/EXA06.md#fi15c02)<sub> Cell</sub> |  |
| **4** |  | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| **3** |  | [fi11c01](systeme/EXA01.md#fi11c01)<sub> Cell</sub> | [fi12c01](systeme/EXA02.md#fi12c01)<sub> Cell</sub> | [fi13c01](systeme/EXA03.md#fi13c01)<sub> Cell</sub> | ┃ | [fi15c01](systeme/EXA06.md#fi15c01)<sub> Cell</sub> |  |
| **2** |  | ┃ | ┃ | ┃ | ┃ | ┃ |  |
| 1 | · | · | · | · | · | · | · |
| 0 |  | fi11pdu-a, fi11pdu-b<sub> PDU</sub> | fi12pdu-a, fi12pdu-b<sub> PDU</sub> | fi13pdu-a, fi13pdu-b<sub> PDU</sub> |  | fi15pdu-a, fi15pdu-b<sub> PDU</sub> |  |

</details>

### Serverraum 2

<p><a href='racks/_fi26___6._Rack_von_FI_in_Serverraum_2_.md'><img src='bilder/_fi26___6._Rack_von_FI_in_Serverraum_2_.svg' width='150' alt='Rack `fi26` (6. Rack von FI in Serverraum 2)'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi21.md'><img src='bilder/fi21.svg' width='150' alt='Rack fi21'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi22.md'><img src='bilder/fi22.svg' width='150' alt='Rack fi22'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi23.md'><img src='bilder/fi23.svg' width='150' alt='Rack fi23'></a>&nbsp;&nbsp;&nbsp;<a href='racks/fi24.md'><img src='bilder/fi24.svg' width='150' alt='Rack fi24'></a></p>

<details><summary>Als Tabelle (eine Zeile je HE, mit Links zu den Geräten)</summary>

| HE | [`fi26` (6. Rack von FI in Serverraum 2)](racks/_fi26___6._Rack_von_FI_in_Serverraum_2_.md)<br> | [fi21](racks/fi21.md)<br>EXA04 | [fi22](racks/fi22.md)<br>EXA05 | [fi23](racks/fi23.md)<br>EXA07 | [fi24](racks/fi24.md)<br>ODA02 |
| ---: | :---: | :---: | :---: | :---: | :---: |
| 32–42 | · | · | · | · | · |
| **31** |  |  |  | [fi23zfs-shelf02](systeme/EXA07.md#fi23zfs-shelf02)<sub> Shelf</sub> |  |
| **30** |  |  |  | ┃ |  |
| **29** |  |  |  | [fi23zfs-shelf01](systeme/EXA07.md#fi23zfs-shelf01)<sub> Shelf</sub> |  |
| **28** |  |  |  | ┃ |  |
| **27** |  |  |  | [fi23zfs02](systeme/EXA07.md#fi23zfs02)<sub> ZFS</sub> |  |
| **26** |  |  |  | ┃ |  |
| **25** |  |  |  | [fi23zfs01](systeme/EXA07.md#fi23zfs01)<sub> ZFS</sub> |  |
| **24** |  |  |  | ┃ |  |
| 23 | · | · | · | · | · |
| **22** |  | [fi21sw-roceb01](systeme/EXA04.md#fi21sw-roceb01)<sub> RoCE</sub> | [fi22sw-roceb01](systeme/EXA05.md#fi22sw-roceb01)<sub> RoCE</sub> | [fi23sw-roceb01](systeme/EXA07.md#fi23sw-roceb01)<sub> RoCE</sub> |  |
| **21** |  | [fi21sw-adm01](systeme/EXA04.md#fi21sw-adm01)<sub> Mgmt</sub> | [fi22sw-adm01](systeme/EXA05.md#fi22sw-adm01)<sub> Mgmt</sub> | [fi23sw-adm01](systeme/EXA07.md#fi23sw-adm01)<sub> Mgmt</sub> |  |
| **20** |  | [fi21sw-rocea01](systeme/EXA04.md#fi21sw-rocea01)<sub> RoCE</sub> | [fi22sw-rocea01](systeme/EXA05.md#fi22sw-rocea01)<sub> RoCE</sub> | [fi23sw-rocea01](systeme/EXA07.md#fi23sw-rocea01)<sub> RoCE</sub> |  |
| 18–19 | · | · | · | · | · |
| **17** |  | [fi21n02](systeme/EXA04.md#fi21n02)<sub> DB</sub> | [fi22n02](systeme/EXA05.md#fi22n02)<sub> DB</sub> | [fi23n02](systeme/EXA07.md#fi23n02)<sub> DB</sub> |  |
| **16** |  | [fi21n01](systeme/EXA04.md#fi21n01)<sub> DB</sub> | [fi22n01](systeme/EXA05.md#fi22n01)<sub> DB</sub> | [fi23n01](systeme/EXA07.md#fi23n01)<sub> DB</sub> |  |
| 14–15 | · | · | · | · | · |
| **13** |  |  |  |  | [fi24n01](systeme/ODA02.md#fi24n01)<sub> ODA</sub> |
| **12** |  |  |  |  | ┃ |
| **11** |  |  | [fi22c05](systeme/EXA05.md#fi22c05)<sub> Cell</sub> |  |  |
| **10** |  |  | ┃ |  |  |
| **9** |  |  | [fi22c04](systeme/EXA05.md#fi22c04)<sub> Cell</sub> |  |  |
| **8** |  |  | ┃ |  |  |
| **7** |  | [fi21c03](systeme/EXA04.md#fi21c03)<sub> Cell</sub> | [fi22c03](systeme/EXA05.md#fi22c03)<sub> Cell</sub> | [fi23c03](systeme/EXA07.md#fi23c03)<sub> Cell</sub> |  |
| **6** |  | ┃ | ┃ | ┃ |  |
| **5** |  | [fi21c02](systeme/EXA04.md#fi21c02)<sub> Cell</sub> | [fi22c02](systeme/EXA05.md#fi22c02)<sub> Cell</sub> | [fi23c02](systeme/EXA07.md#fi23c02)<sub> Cell</sub> |  |
| **4** |  | ┃ | ┃ | ┃ |  |
| **3** |  | [fi21c01](systeme/EXA04.md#fi21c01)<sub> Cell</sub> | [fi22c01](systeme/EXA05.md#fi22c01)<sub> Cell</sub> | [fi23c01](systeme/EXA07.md#fi23c01)<sub> Cell</sub> |  |
| **2** |  | ┃ | ┃ | ┃ |  |
| 1 | · | · | · | · | · |
| 0 |  | fi21pdu-a, fi21pdu-b<sub> PDU</sub> | fi22pdu-a, fi22pdu-b<sub> PDU</sub> | fi23pdu-a, fi23pdu-b<sub> PDU</sub> |  |

</details>

## Raumplan

### Grundriss Serverraum 1

| Reihe | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **FI** | [**fi11**](racks/fi11.md)<br>EXA01 | [**fi12**](racks/fi12.md)<br>EXA02 | [**fi13**](racks/fi13.md)<br>EXA03 | [**fi14**](racks/fi14.md)<br>EXA03 | [**fi15**](racks/fi15.md)<br>EXA06 | [**fi16**](racks/fi16.md)<br>ODA01 | · | · |

### Grundriss Serverraum 2

| Reihe | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **FI** | [**fi21**](racks/fi21.md)<br>EXA04 | [**fi22**](racks/fi22.md)<br>EXA05 | [**fi23**](racks/fi23.md)<br>EXA07 | [**fi24**](racks/fi24.md)<br>ODA02 | · | · | · | · |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Systeme

| System | Modell | Rolle | Racks | DB-Server | Cells | VMs | Cluster | Datenbanken |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [EXA01](systeme/EXA01.md) | Oracle Exadata X11M, Quarter Rack HC (KVM) | ERP-Konsolidierung, virtualisiert (2 VM-Cluster) | [fi11](racks/fi11.md) | 2 | 3 | 4 | 2 | 3 |
| [EXA02](systeme/EXA02.md) | Oracle Exadata X11M, Half Rack HC | Produktion Finanzen, HR, CRM (Primary-Standort) | [fi12](racks/fi12.md) | 4 | 7 | 0 | 1 | 3 |
| [EXA03](systeme/EXA03.md) | Oracle Exadata X10M, Full Rack HC + ZFS ZS9-2 | Data Warehouse und Billing; ZFS als Backup-Ziel | [fi13](racks/fi13.md), [fi14](racks/fi14.md) | 8 | 14 | 0 | 1 | 4 |
| [EXA04](systeme/EXA04.md) | Oracle Exadata X9M-2, Eighth Rack HC | Disaster Recovery für Finanzen und HR | [fi21](racks/fi21.md) | 2 | 3 | 0 | 1 | 2 |
| [EXA05](systeme/EXA05.md) | Oracle Exadata X8M-2, Elastic (2 DB-Server, 5 Storage Cells) | Disaster Recovery für CRM und Billing | [fi22](racks/fi22.md) | 2 | 5 | 0 | 1 | 2 |
| [EXA06](systeme/EXA06.md) | Oracle Exadata X11M, Elastic EF (3 DB-Server, 3 EF Cells, KVM) | Zahlungsverkehr, latenzkritisch, virtualisiert | [fi15](racks/fi15.md) | 3 | 3 | 5 | 2 | 2 |
| [EXA07](systeme/EXA07.md) | Oracle Exadata X10M, Quarter Rack HC + ZFS ZS9-2 MR im Rack | Entwicklung und Test; ZFS für Snapshots und Klone | [fi23](racks/fi23.md) | 2 | 3 | 0 | 1 | 3 |
| [ODA01](systeme/ODA01.md) | Oracle Database Appliance X11-HA | Test- und Entwicklungsdatenbanken | [fi16](racks/fi16.md) | 2 | 0 | 0 | 1 | 3 |
| [ODA02](systeme/ODA02.md) | Oracle Database Appliance X11-L | Kleinere Fachanwendungen | [fi24](racks/fi24.md) | 1 | 0 | 0 | 1 | 1 |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Datenbanken

| DB Unique Name | Typ | Version | Rolle | Umgebung | System | Cluster | Größe | Data Guard |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- |
| [ANAPRD](systeme/EXA03.md#db-anaprd) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | fi13clu01 | 33,5 TB |  |
| [BILLPRD_DC1](systeme/EXA03.md#db-billprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA03](systeme/EXA03.md) | fi13clu01 | 24,3 TB | Primary → BILLPRD_DC2 |
| [BILLPRD_DC2](systeme/EXA05.md#db-billprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA05](systeme/EXA05.md) | fi22clu01 | 24,3 TB | Physical Standby ← BILLPRD_DC1 |
| [CRMPRD_DC1](systeme/EXA02.md#db-crmprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | fi12clu01 | 7,8 TB | Primary → CRMPRD_DC2 |
| [CRMPRD_DC2](systeme/EXA05.md#db-crmprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA05](systeme/EXA05.md) | fi22clu01 | 7,8 TB | Physical Standby ← CRMPRD_DC1 |
| [DWHPRD_DC1](systeme/EXA03.md#db-dwhprd_dc1) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | fi13clu01 | 186,0 TB |  |
| [ERPPRD](systeme/EXA01.md#db-erpprd) | RAC | 19.25 | Primary | PROD | [EXA01](systeme/EXA01.md) | fi11clu01 | 12,6 TB |  |
| [FACHPRD](systeme/ODA02.md#db-fachprd) | Single Instance | 19.25 | Primary | PROD | [ODA02](systeme/ODA02.md) | fi24n01-has | 3,6 TB |  |
| [FINPRD_DC1](systeme/EXA02.md#db-finprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | fi12clu01 | 18,4 TB | Primary → FINPRD_DC2 |
| [FINPRD_DC2](systeme/EXA04.md#db-finprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA04](systeme/EXA04.md) | fi21clu01 | 18,4 TB | Physical Standby ← FINPRD_DC1 |
| [HRPRD_DC1](systeme/EXA02.md#db-hrprd_dc1) | RAC | 19.25 | Primary | PROD | [EXA02](systeme/EXA02.md) | fi12clu01 | 2,1 TB | Primary → HRPRD_DC2 |
| [HRPRD_DC2](systeme/EXA04.md#db-hrprd_dc2) | RAC | 19.25 | Physical Standby | PROD (DR) | [EXA04](systeme/EXA04.md) | fi21clu01 | 2,1 TB | Physical Standby ← HRPRD_DC1 |
| [LOGPRD](systeme/EXA03.md#db-logprd) | RAC | 23.6 | Primary | PROD | [EXA03](systeme/EXA03.md) | fi13clu01 | 61,7 TB |  |
| [PAYPRD](systeme/EXA06.md#db-payprd) | RAC | 23.6 | Primary | PROD | [EXA06](systeme/EXA06.md) | fi15clu01 | 9,2 TB |  |
| [QADB](systeme/EXA07.md#db-qadb) | Single Instance | 19.25 | Primary | PROD | [EXA07](systeme/EXA07.md) | fi23clu01 | 2,2 TB |  |
| [APPDEV](systeme/EXA07.md#db-appdev) | RAC | 23.6 | Primary | DEV | [EXA07](systeme/EXA07.md) | fi23clu01 | 4,2 TB |  |
| [APPTST](systeme/EXA07.md#db-apptst) | RAC | 19.25 | Primary | TEST | [EXA07](systeme/EXA07.md) | fi23clu01 | 5,0 TB |  |
| [CRMTST](systeme/ODA01.md#db-crmtst) | RAC One Node | 19.25 | Primary | TEST | [ODA01](systeme/ODA01.md) | fi16clu01 | 3,2 TB |  |
| [DEVCDB](systeme/ODA01.md#db-devcdb) | Single Instance | 19.25 | Primary | DEV | [ODA01](systeme/ODA01.md) | fi16clu01 | 0,8 TB |  |
| [ERPDEV](systeme/EXA01.md#db-erpdev) | Single Instance | 23.6 | Primary | DEV | [EXA01](systeme/EXA01.md) | fi11clu02 | 1,4 TB |  |
| [ERPTST](systeme/EXA01.md#db-erptst) | RAC | 19.25 | Primary | TEST | [EXA01](systeme/EXA01.md) | fi11clu02 | 6,1 TB |  |
| [FINTST](systeme/ODA01.md#db-fintst) | RAC | 19.25 | Primary | TEST | [ODA01](systeme/ODA01.md) | fi16clu01 | 4,5 TB |  |
| [PAYTST](systeme/EXA06.md#db-paytst) | RAC | 23.6 | Primary | TEST | [EXA06](systeme/EXA06.md) | fi15clu02 | 3,0 TB |  |

[↑ Zurück zur Rack-Ansicht](README.md#rack-ansicht)

## Data Guard

```mermaid
flowchart LR
  D1[("FINPRD_DC1<br/>EXA02 · fi12clu01")]
  D2[("FINPRD_DC2<br/>EXA04 · fi21clu01")]
  D1 == Redo ==> D2
  D3[("HRPRD_DC1<br/>EXA02 · fi12clu01")]
  D4[("HRPRD_DC2<br/>EXA04 · fi21clu01")]
  D3 == Redo ==> D4
  D5[("CRMPRD_DC1<br/>EXA02 · fi12clu01")]
  D6[("CRMPRD_DC2<br/>EXA05 · fi22clu01")]
  D5 == Redo ==> D6
  D7[("BILLPRD_DC1<br/>EXA03 · fi13clu01")]
  D8[("BILLPRD_DC2<br/>EXA05 · fi22clu01")]
  D7 == Redo ==> D8
```

