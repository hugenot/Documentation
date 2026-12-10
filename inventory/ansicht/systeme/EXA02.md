[Rack-Ansicht](../README.md#rack-ansicht) › [fi12](../racks/fi12.md) › **EXA02**

# EXA02

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Half Rack HC |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Produktion Finanzen, HR, CRM (Primary-Standort) |
| Racks | [fi12](../racks/fi12.md) |
| Dokumentation | [Betriebshandbuch EXA02](https://confluence.corp.example/display/INFRA/EXA02) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi12clu01 · GI 23.6"]
    direction LR
    C1N1["fi12n01<br/>10.20.2.11"]
    C1N2["fi12n02<br/>10.20.2.12"]
    C1N3["fi12n03<br/>10.20.2.13"]
    C1N4["fi12n04<br/>10.20.2.14"]
  end
  C1 --> C1D1[("FINPRD_DC1<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D2[("HRPRD_DC1<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("CRMPRD_DC1<br/>19.25 · RAC<br/>Primary")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["7× Storage Cell<br/>X11M HC Storage Server"]
  NET --- S1
```

## Cluster

### fi12clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi12clu01-scan.corp.example | 10.20.2.31, 10.20.2.32, 10.20.2.33 | 10.20.2.21, 10.20.2.22, 10.20.2.23, 10.20.2.24 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi12n01](#fi12n01) |  | [fi12](../racks/fi12.md#fi12n01) | 16 | 10.20.2.11 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [fi12n02](#fi12n02) |  | [fi12](../racks/fi12.md#fi12n02) | 17 | 10.20.2.12 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [fi12n03](#fi12n03) |  | [fi12](../racks/fi12.md#fi12n03) | 18 | 10.20.2.13 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [fi12n04](#fi12n04) |  | [fi12](../racks/fi12.md#fi12n04) | 19 | 10.20.2.14 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |

Datenbanken: [FINPRD_DC1](#db-finprd_dc1), [HRPRD_DC1](#db-hrprd_dc1), [CRMPRD_DC1](#db-crmprd_dc1)

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-finprd_dc1"></a>**FINPRD_DC1** | FINPRD | RAC | 19.25 | Primary | fi12clu01 | FINPDB1, FINPDB2 | 18,4 TB | 384 GB | PROD | Primary → FINPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| <a id="db-hrprd_dc1"></a>**HRPRD_DC1** | HRPRD | RAC | 19.25 | Primary | fi12clu01 | HRPDB | 2,1 TB | 96 GB | PROD | Primary → HRPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |
| <a id="db-crmprd_dc1"></a>**CRMPRD_DC1** | CRMPRD | RAC | 19.25 | Primary | fi12clu01 | CRMPDB | 7,8 TB | 192 GB | PROD | Primary → CRMPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi12n01"></a>**fi12n01** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n01) | 16 | 10.10.2.11 | 10.10.2.21 | 10.20.2.11 | 10.30.2.11 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi12n01) |
| <a id="fi12n02"></a>**fi12n02** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n02) | 17 | 10.10.2.12 | 10.10.2.22 | 10.20.2.12 | 10.30.2.12 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi12n02) |
| <a id="fi12n03"></a>**fi12n03** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n03) | 18 | 10.10.2.13 | 10.10.2.23 | 10.20.2.13 | 10.30.2.13 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D03 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi12n03) |
| <a id="fi12n04"></a>**fi12n04** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n04) | 19 | 10.10.2.14 | 10.10.2.24 | 10.20.2.14 | 10.30.2.14 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D04 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi12n04) |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi12c01"></a>**fi12c01** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c01) | 2-3 | 10.10.2.101 | 10.10.2.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C01 |
| <a id="fi12c02"></a>**fi12c02** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c02) | 4-5 | 10.10.2.102 | 10.10.2.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C02 |
| <a id="fi12c03"></a>**fi12c03** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c03) | 6-7 | 10.10.2.103 | 10.10.2.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C03 |
| <a id="fi12c04"></a>**fi12c04** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c04) | 8-9 | 10.10.2.104 | 10.10.2.124 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C04 |
| <a id="fi12c05"></a>**fi12c05** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c05) | 10-11 | 10.10.2.105 | 10.10.2.125 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C05 |
| <a id="fi12c06"></a>**fi12c06** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c06) | 12-13 | 10.10.2.106 | 10.10.2.126 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C06 |
| <a id="fi12c07"></a>**fi12c07** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c07) | 14-15 | 10.10.2.107 | 10.10.2.127 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C07 |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi12sw-adm01"></a>**fi12sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi12](../racks/fi12.md#fi12sw-adm01) | 21 | 10.10.2.50 | FDO22A03 | Managementnetz |
| <a id="fi12pdu-a"></a>**fi12pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi12](../racks/fi12.md#fi12pdu-a) | 0 | 10.10.2.61 |  | Stromkreis A |
| <a id="fi12sw-rocea01"></a>**fi12sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi12](../racks/fi12.md#fi12sw-rocea01) | 20 | 10.10.2.51 | FDO22A01 | Leaf A, 100 Gb/s |
| <a id="fi12sw-roceb01"></a>**fi12sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi12](../racks/fi12.md#fi12sw-roceb01) | 22 | 10.10.2.52 | FDO22A02 | Leaf B, 100 Gb/s |
| <a id="fi12pdu-b"></a>**fi12pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi12](../racks/fi12.md#fi12pdu-b) | 0 | 10.10.2.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

