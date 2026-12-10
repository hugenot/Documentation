[Rack-Ansicht](../README.md#rack-ansicht) › [fi22](../racks/fi22.md) › **EXA05**

# EXA05

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X8M-2, Elastic (2 DB-Server, 5 Storage Cells) |
| Software | Exadata System Software 23.1.22.0.0.241210 |
| Rolle | Disaster Recovery für CRM und Billing |
| Racks | [fi22](../racks/fi22.md) |
| Dokumentation | [Betriebshandbuch EXA05](https://confluence.corp.example/display/INFRA/EXA05) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi22clu01 · GI 19.25"]
    direction LR
    C1N1["fi22n01<br/>10.20.6.11"]
    C1N2["fi22n02<br/>10.20.6.12"]
  end
  C1 --> C1D1[("CRMPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  C1 --> C1D2[("BILLPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["5× Storage Cell<br/>X8M-2 HC Storage Server"]
  NET --- S1
```

## Cluster

### fi22clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi22clu01-scan.corp.example | 10.20.6.31, 10.20.6.32, 10.20.6.33 | 10.20.6.21, 10.20.6.22 | 19.25 | Exadata 23.1.22.0.0.241210 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi22n01](#fi22n01) |  | [fi22](../racks/fi22.md#fi22n01) | 16 | 10.20.6.11 | 2× Intel Xeon 8260, 48 Kerne | 768 GB |
| [fi22n02](#fi22n02) |  | [fi22](../racks/fi22.md#fi22n02) | 17 | 10.20.6.12 | 2× Intel Xeon 8260, 48 Kerne | 768 GB |

Datenbanken: [CRMPRD_DC2](#db-crmprd_dc2), [BILLPRD_DC2](#db-billprd_dc2)

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi22](../racks/fi22.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-crmprd_dc2"></a>**CRMPRD_DC2** | CRMPRD | RAC | 19.25 | Physical Standby | fi22clu01 | CRMPDB | 7,8 TB | 128 GB | PROD (DR) | Physical Standby ← CRMPRD_DC1 | Keins (Sicherung über Primary) | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |
| <a id="db-billprd_dc2"></a>**BILLPRD_DC2** | BILLPRD | RAC | 19.25 | Physical Standby | fi22clu01 | BILLPDB | 24,3 TB | 256 GB | PROD (DR) | Physical Standby ← BILLPRD_DC1 | Keins (Sicherung über Primary) | Team Billing | [Datenbankblatt BILLPRD](https://confluence.corp.example/display/DBA/BILLPRD) |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi22](../racks/fi22.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi22n01"></a>**fi22n01** | DB Server | X8M-2 Database Server | [fi22](../racks/fi22.md#fi22n01) | 16 | 10.10.6.11 | 10.10.6.21 | 10.20.6.11 | 10.30.6.11 | 2× Intel Xeon 8260, 48 Kerne | 768 GB | 4× 1,2 TB HDD | AK0806D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi22n01) |
| <a id="fi22n02"></a>**fi22n02** | DB Server | X8M-2 Database Server | [fi22](../racks/fi22.md#fi22n02) | 17 | 10.10.6.12 | 10.10.6.22 | 10.20.6.12 | 10.30.6.12 | 2× Intel Xeon 8260, 48 Kerne | 768 GB | 4× 1,2 TB HDD | AK0806D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi22n02) |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi22](../racks/fi22.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi22c01"></a>**fi22c01** | Storage Cell | X8M-2 HC Storage Server | [fi22](../racks/fi22.md#fi22c01) | 2-3 | 10.10.6.101 | 10.10.6.121 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0806C01 |
| <a id="fi22c02"></a>**fi22c02** | Storage Cell | X8M-2 HC Storage Server | [fi22](../racks/fi22.md#fi22c02) | 4-5 | 10.10.6.102 | 10.10.6.122 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0806C02 |
| <a id="fi22c03"></a>**fi22c03** | Storage Cell | X8M-2 HC Storage Server | [fi22](../racks/fi22.md#fi22c03) | 6-7 | 10.10.6.103 | 10.10.6.123 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0806C03 |
| <a id="fi22c04"></a>**fi22c04** | Storage Cell | X8M-2 HC Storage Server | [fi22](../racks/fi22.md#fi22c04) | 8-9 | 10.10.6.104 | 10.10.6.124 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0806C04 |
| <a id="fi22c05"></a>**fi22c05** | Storage Cell | X8M-2 HC Storage Server | [fi22](../racks/fi22.md#fi22c05) | 10-11 | 10.10.6.105 | 10.10.6.125 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0806C05 |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi22](../racks/fi22.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi22sw-rocea01"></a>**fi22sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi22](../racks/fi22.md#fi22sw-rocea01) | 20 | 10.10.6.51 | FDO26A01 | Leaf A, 100 Gb/s |
| <a id="fi22sw-adm01"></a>**fi22sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi22](../racks/fi22.md#fi22sw-adm01) | 21 | 10.10.6.50 | FDO26A03 | Managementnetz |
| <a id="fi22sw-roceb01"></a>**fi22sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi22](../racks/fi22.md#fi22sw-roceb01) | 22 | 10.10.6.52 | FDO26A02 | Leaf B, 100 Gb/s |
| <a id="fi22pdu-a"></a>**fi22pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi22](../racks/fi22.md#fi22pdu-a) | 0 | 10.10.6.61 |  | Stromkreis A |
| <a id="fi22pdu-b"></a>**fi22pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi22](../racks/fi22.md#fi22pdu-b) | 0 | 10.10.6.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi22](../racks/fi22.md)

