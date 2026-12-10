[Rack-Ansicht](../README.md#rack-ansicht) › [DC1-A04](../racks/DC1-A04.md) › **EXA02**

# EXA02

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Half Rack HC |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Produktion Finanzen, HR, CRM (Primary-Standort) |
| Racks | [DC1-A04](../racks/DC1-A04.md) |
| Dokumentation | [Betriebshandbuch EXA02](https://confluence.corp.example/display/INFRA/EXA02) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa02clu01 · GI 23.6"]
    direction LR
    C1N1["exa02dbadm01<br/>10.20.2.11"]
    C1N2["exa02dbadm02<br/>10.20.2.12"]
    C1N3["exa02dbadm03<br/>10.20.2.13"]
    C1N4["exa02dbadm04<br/>10.20.2.14"]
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

### exa02clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa02clu01-scan.corp.example | 10.20.2.31, 10.20.2.32, 10.20.2.33 | 10.20.2.21, 10.20.2.22, 10.20.2.23, 10.20.2.24 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa02dbadm01](#exa02dbadm01) |  | [DC1-A04](../racks/DC1-A04.md#exa02dbadm01) | 16 | 10.20.2.11 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [exa02dbadm02](#exa02dbadm02) |  | [DC1-A04](../racks/DC1-A04.md#exa02dbadm02) | 17 | 10.20.2.12 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [exa02dbadm03](#exa02dbadm03) |  | [DC1-A04](../racks/DC1-A04.md#exa02dbadm03) | 18 | 10.20.2.13 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |
| [exa02dbadm04](#exa02dbadm04) |  | [DC1-A04](../racks/DC1-A04.md#exa02dbadm04) | 19 | 10.20.2.14 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB |

Datenbanken: [FINPRD_DC1](#db-finprd_dc1), [HRPRD_DC1](#db-hrprd_dc1), [CRMPRD_DC1](#db-crmprd_dc1)

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A04](../racks/DC1-A04.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-finprd_dc1"></a>**FINPRD_DC1** | FINPRD | RAC | 19.25 | Primary | exa02clu01 | FINPDB1, FINPDB2 | 18,4 TB | 384 GB | PROD | Primary → FINPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| <a id="db-hrprd_dc1"></a>**HRPRD_DC1** | HRPRD | RAC | 19.25 | Primary | exa02clu01 | HRPDB | 2,1 TB | 96 GB | PROD | Primary → HRPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |
| <a id="db-crmprd_dc1"></a>**CRMPRD_DC1** | CRMPRD | RAC | 19.25 | Primary | exa02clu01 | CRMPDB | 7,8 TB | 192 GB | PROD | Primary → CRMPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A04](../racks/DC1-A04.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa02dbadm01"></a>**exa02dbadm01** | DB Server | X11M Database Server | [DC1-A04](../racks/DC1-A04.md#exa02dbadm01) | 16 | 10.10.2.11 | 10.10.2.21 | 10.20.2.11 | 10.30.2.11 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa02dbadm01) |
| <a id="exa02dbadm02"></a>**exa02dbadm02** | DB Server | X11M Database Server | [DC1-A04](../racks/DC1-A04.md#exa02dbadm02) | 17 | 10.10.2.12 | 10.10.2.22 | 10.20.2.12 | 10.30.2.12 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa02dbadm02) |
| <a id="exa02dbadm03"></a>**exa02dbadm03** | DB Server | X11M Database Server | [DC1-A04](../racks/DC1-A04.md#exa02dbadm03) | 18 | 10.10.2.13 | 10.10.2.23 | 10.20.2.13 | 10.30.2.13 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D03 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa02dbadm03) |
| <a id="exa02dbadm04"></a>**exa02dbadm04** | DB Server | X11M Database Server | [DC1-A04](../racks/DC1-A04.md#exa02dbadm04) | 19 | 10.10.2.14 | 10.10.2.24 | 10.20.2.14 | 10.30.2.14 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D04 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa02dbadm04) |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A04](../racks/DC1-A04.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa02celadm01"></a>**exa02celadm01** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm01) | 2-3 | 10.10.2.101 | 10.10.2.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C01 |
| <a id="exa02celadm02"></a>**exa02celadm02** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm02) | 4-5 | 10.10.2.102 | 10.10.2.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C02 |
| <a id="exa02celadm03"></a>**exa02celadm03** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm03) | 6-7 | 10.10.2.103 | 10.10.2.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C03 |
| <a id="exa02celadm04"></a>**exa02celadm04** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm04) | 8-9 | 10.10.2.104 | 10.10.2.124 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C04 |
| <a id="exa02celadm05"></a>**exa02celadm05** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm05) | 10-11 | 10.10.2.105 | 10.10.2.125 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C05 |
| <a id="exa02celadm06"></a>**exa02celadm06** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm06) | 12-13 | 10.10.2.106 | 10.10.2.126 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C06 |
| <a id="exa02celadm07"></a>**exa02celadm07** | Storage Cell | X11M HC Storage Server | [DC1-A04](../racks/DC1-A04.md#exa02celadm07) | 14-15 | 10.10.2.107 | 10.10.2.127 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C07 |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A04](../racks/DC1-A04.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa02sw-rocea"></a>**exa02sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A04](../racks/DC1-A04.md#exa02sw-rocea) | 20 | 10.10.2.51 | FDO22A01 | Leaf A, 100 Gb/s |
| <a id="exa02sw-adm"></a>**exa02sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC1-A04](../racks/DC1-A04.md#exa02sw-adm) | 21 | 10.10.2.50 | FDO22A03 | Managementnetz |
| <a id="exa02sw-roceb"></a>**exa02sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A04](../racks/DC1-A04.md#exa02sw-roceb) | 22 | 10.10.2.52 | FDO22A02 | Leaf B, 100 Gb/s |
| <a id="exa02-pdua"></a>**exa02-pdua** | PDU | PDU 22 kW, 3-phasig | [DC1-A04](../racks/DC1-A04.md#exa02-pdua) | 0 | 10.10.2.61 |  | Stromkreis A |
| <a id="exa02-pdub"></a>**exa02-pdub** | PDU | PDU 22 kW, 3-phasig | [DC1-A04](../racks/DC1-A04.md#exa02-pdub) | 0 | 10.10.2.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A04](../racks/DC1-A04.md)

