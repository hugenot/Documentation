[Rack-Ansicht](../README.md#rack-ansicht) › [fi21](../racks/fi21.md) › **EXA04**

# EXA04

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X9M-2, Eighth Rack HC |
| Software | Exadata System Software 24.1.8.0.0.250109 |
| Rolle | Disaster Recovery für Finanzen und HR |
| Racks | [fi21](../racks/fi21.md) |
| Dokumentation | [Betriebshandbuch EXA04](https://confluence.corp.example/display/INFRA/EXA04) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi21clu01 · GI 19.25"]
    direction LR
    C1N1["fi21n01<br/>10.20.5.11"]
    C1N2["fi21n02<br/>10.20.5.12"]
  end
  C1 --> C1D1[("FINPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  C1 --> C1D2[("HRPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["3× Storage Cell<br/>X9M-2 HC Storage Server (Eighth)"]
  NET --- S1
```

## Cluster

### fi21clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi21clu01-scan.corp.example | 10.20.5.31, 10.20.5.32, 10.20.5.33 | 10.20.5.21, 10.20.5.22 | 19.25 | Exadata 24.1.8.0.0.250109 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi21n01](#fi21n01) |  | [fi21](../racks/fi21.md#fi21n01) | 16 | 10.20.5.11 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB |
| [fi21n02](#fi21n02) |  | [fi21](../racks/fi21.md#fi21n02) | 17 | 10.20.5.12 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB |

Datenbanken: [FINPRD_DC2](#db-finprd_dc2), [HRPRD_DC2](#db-hrprd_dc2)

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi21](../racks/fi21.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-finprd_dc2"></a>**FINPRD_DC2** | FINPRD | RAC | 19.25 | Physical Standby | fi21clu01 | FINPDB1, FINPDB2 | 18,4 TB | 256 GB | PROD (DR) | Physical Standby ← FINPRD_DC1 | Keins (Sicherung über Primary) | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| <a id="db-hrprd_dc2"></a>**HRPRD_DC2** | HRPRD | RAC | 19.25 | Physical Standby | fi21clu01 | HRPDB | 2,1 TB | 64 GB | PROD (DR) | Physical Standby ← HRPRD_DC1 | Keins (Sicherung über Primary) | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi21](../racks/fi21.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi21n01"></a>**fi21n01** | DB Server | X9M-2 Database Server | [fi21](../racks/fi21.md#fi21n01) | 16 | 10.10.5.11 | 10.10.5.21 | 10.20.5.11 | 10.30.5.11 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB | 4× 1,2 TB HDD | AK0905D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi21n01) |
| <a id="fi21n02"></a>**fi21n02** | DB Server | X9M-2 Database Server | [fi21](../racks/fi21.md#fi21n02) | 17 | 10.10.5.12 | 10.10.5.22 | 10.20.5.12 | 10.30.5.12 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB | 4× 1,2 TB HDD | AK0905D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi21n02) |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi21](../racks/fi21.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi21c01"></a>**fi21c01** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [fi21](../racks/fi21.md#fi21c01) | 2-3 | 10.10.5.101 | 10.10.5.121 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0905C01 |
| <a id="fi21c02"></a>**fi21c02** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [fi21](../racks/fi21.md#fi21c02) | 4-5 | 10.10.5.102 | 10.10.5.122 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0905C02 |
| <a id="fi21c03"></a>**fi21c03** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [fi21](../racks/fi21.md#fi21c03) | 6-7 | 10.10.5.103 | 10.10.5.123 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0905C03 |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi21](../racks/fi21.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi21sw-rocea01"></a>**fi21sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi21](../racks/fi21.md#fi21sw-rocea01) | 20 | 10.10.5.51 | FDO25A01 | Leaf A, 100 Gb/s |
| <a id="fi21sw-adm01"></a>**fi21sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi21](../racks/fi21.md#fi21sw-adm01) | 21 | 10.10.5.50 | FDO25A03 | Managementnetz |
| <a id="fi21sw-roceb01"></a>**fi21sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi21](../racks/fi21.md#fi21sw-roceb01) | 22 | 10.10.5.52 | FDO25A02 | Leaf B, 100 Gb/s |
| <a id="fi21pdu-a"></a>**fi21pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi21](../racks/fi21.md#fi21pdu-a) | 0 | 10.10.5.61 |  | Stromkreis A |
| <a id="fi21pdu-b"></a>**fi21pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi21](../racks/fi21.md#fi21pdu-b) | 0 | 10.10.5.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi21](../racks/fi21.md)

