[Rack-Ansicht](../README.md#rack-ansicht) › [DC2-B03](../racks/DC2-B03.md) › **EXA05**

# EXA05

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X8M-2, Elastic (2 DB-Server, 5 Storage Cells) |
| Software | Exadata System Software 23.1.22.0.0.241210 |
| Rolle | Disaster Recovery für CRM und Billing |
| Racks | [DC2-B03](../racks/DC2-B03.md) |
| Dokumentation | [Betriebshandbuch EXA05](https://confluence.corp.example/display/INFRA/EXA05) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa05clu01 · GI 19.25"]
    direction LR
    C1N1["exa05dbadm01<br/>10.20.5.11"]
    C1N2["exa05dbadm02<br/>10.20.5.12"]
  end
  C1 --> C1D1[("CRMPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  C1 --> C1D2[("BILLPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["5× Storage Cell<br/>X8M-2 HC Storage Server"]
  NET --- S1
```

## Cluster

### exa05clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa05clu01-scan.corp.example | 10.20.5.31, 10.20.5.32, 10.20.5.33 | 10.20.5.21, 10.20.5.22 | 19.25 | Exadata 23.1.22.0.0.241210 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa05dbadm01](#exa05dbadm01) |  | [DC2-B03](../racks/DC2-B03.md#exa05dbadm01) | 16 | 10.20.5.11 | 2× Intel Xeon 8260, 48 Kerne | 768 GB |
| [exa05dbadm02](#exa05dbadm02) |  | [DC2-B03](../racks/DC2-B03.md#exa05dbadm02) | 17 | 10.20.5.12 | 2× Intel Xeon 8260, 48 Kerne | 768 GB |

Datenbanken: [CRMPRD_DC2](#db-crmprd_dc2), [BILLPRD_DC2](#db-billprd_dc2)

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B03](../racks/DC2-B03.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-crmprd_dc2"></a>**CRMPRD_DC2** | CRMPRD | RAC | 19.25 | Physical Standby | exa05clu01 | CRMPDB | 7,8 TB | 128 GB | PROD (DR) | Physical Standby ← CRMPRD_DC1 | Keins (Sicherung über Primary) | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |
| <a id="db-billprd_dc2"></a>**BILLPRD_DC2** | BILLPRD | RAC | 19.25 | Physical Standby | exa05clu01 | BILLPDB | 24,3 TB | 256 GB | PROD (DR) | Physical Standby ← BILLPRD_DC1 | Keins (Sicherung über Primary) | Team Billing | [Datenbankblatt BILLPRD](https://confluence.corp.example/display/DBA/BILLPRD) |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B03](../racks/DC2-B03.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa05dbadm01"></a>**exa05dbadm01** | DB Server | X8M-2 Database Server | [DC2-B03](../racks/DC2-B03.md#exa05dbadm01) | 16 | 10.10.5.11 | 10.10.5.21 | 10.20.5.11 | 10.30.5.11 | 2× Intel Xeon 8260, 48 Kerne | 768 GB | 4× 1,2 TB HDD | AK0805D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa05dbadm01) |
| <a id="exa05dbadm02"></a>**exa05dbadm02** | DB Server | X8M-2 Database Server | [DC2-B03](../racks/DC2-B03.md#exa05dbadm02) | 17 | 10.10.5.12 | 10.10.5.22 | 10.20.5.12 | 10.30.5.12 | 2× Intel Xeon 8260, 48 Kerne | 768 GB | 4× 1,2 TB HDD | AK0805D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa05dbadm02) |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B03](../racks/DC2-B03.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa05celadm01"></a>**exa05celadm01** | Storage Cell | X8M-2 HC Storage Server | [DC2-B03](../racks/DC2-B03.md#exa05celadm01) | 2-3 | 10.10.5.101 | 10.10.5.121 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0805C01 |
| <a id="exa05celadm02"></a>**exa05celadm02** | Storage Cell | X8M-2 HC Storage Server | [DC2-B03](../racks/DC2-B03.md#exa05celadm02) | 4-5 | 10.10.5.102 | 10.10.5.122 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0805C02 |
| <a id="exa05celadm03"></a>**exa05celadm03** | Storage Cell | X8M-2 HC Storage Server | [DC2-B03](../racks/DC2-B03.md#exa05celadm03) | 6-7 | 10.10.5.103 | 10.10.5.123 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0805C03 |
| <a id="exa05celadm04"></a>**exa05celadm04** | Storage Cell | X8M-2 HC Storage Server | [DC2-B03](../racks/DC2-B03.md#exa05celadm04) | 8-9 | 10.10.5.104 | 10.10.5.124 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0805C04 |
| <a id="exa05celadm05"></a>**exa05celadm05** | Storage Cell | X8M-2 HC Storage Server | [DC2-B03](../racks/DC2-B03.md#exa05celadm05) | 10-11 | 10.10.5.105 | 10.10.5.125 | 2× Intel Xeon 5218, 32 Kerne | 384 GB | 12× 14 TB HDD, 4× 6,4 TB Flash | AK0805C05 |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B03](../racks/DC2-B03.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa05sw-rocea"></a>**exa05sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-B03](../racks/DC2-B03.md#exa05sw-rocea) | 20 | 10.10.5.51 | FDO25A01 | Leaf A, 100 Gb/s |
| <a id="exa05sw-adm"></a>**exa05sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC2-B03](../racks/DC2-B03.md#exa05sw-adm) | 21 | 10.10.5.50 | FDO25A03 | Managementnetz |
| <a id="exa05sw-roceb"></a>**exa05sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-B03](../racks/DC2-B03.md#exa05sw-roceb) | 22 | 10.10.5.52 | FDO25A02 | Leaf B, 100 Gb/s |
| <a id="exa05-pdua"></a>**exa05-pdua** | PDU | PDU 22 kW, 3-phasig | [DC2-B03](../racks/DC2-B03.md#exa05-pdua) | 0 | 10.10.5.61 |  | Stromkreis A |
| <a id="exa05-pdub"></a>**exa05-pdub** | PDU | PDU 22 kW, 3-phasig | [DC2-B03](../racks/DC2-B03.md#exa05-pdub) | 0 | 10.10.5.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa05) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B03](../racks/DC2-B03.md)

