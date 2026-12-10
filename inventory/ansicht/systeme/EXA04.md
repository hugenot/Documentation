[Rack-Ansicht](../README.md#rack-ansicht) › [DC2-B02](../racks/DC2-B02.md) › **EXA04**

# EXA04

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X9M-2, Eighth Rack HC |
| Software | Exadata System Software 24.1.8.0.0.250109 |
| Rolle | Disaster Recovery für Finanzen und HR |
| Racks | [DC2-B02](../racks/DC2-B02.md) |
| Dokumentation | [Betriebshandbuch EXA04](https://confluence.corp.example/display/INFRA/EXA04) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa04clu01 · GI 19.25"]
    direction LR
    C1N1["exa04dbadm01<br/>10.20.4.11"]
    C1N2["exa04dbadm02<br/>10.20.4.12"]
  end
  C1 --> C1D1[("FINPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  C1 --> C1D2[("HRPRD_DC2<br/>19.25 · RAC<br/>Physical Standby")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["3× Storage Cell<br/>X9M-2 HC Storage Server (Eighth)"]
  NET --- S1
```

## Cluster

### exa04clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa04clu01-scan.corp.example | 10.20.4.31, 10.20.4.32, 10.20.4.33 | 10.20.4.21, 10.20.4.22 | 19.25 | Exadata 24.1.8.0.0.250109 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa04dbadm01](#exa04dbadm01) |  | [DC2-B02](../racks/DC2-B02.md#exa04dbadm01) | 16 | 10.20.4.11 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB |
| [exa04dbadm02](#exa04dbadm02) |  | [DC2-B02](../racks/DC2-B02.md#exa04dbadm02) | 17 | 10.20.4.12 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB |

Datenbanken: [FINPRD_DC2](#db-finprd_dc2), [HRPRD_DC2](#db-hrprd_dc2)

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B02](../racks/DC2-B02.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-finprd_dc2"></a>**FINPRD_DC2** | FINPRD | RAC | 19.25 | Physical Standby | exa04clu01 | FINPDB1, FINPDB2 | 18,4 TB | 256 GB | PROD (DR) | Physical Standby ← FINPRD_DC1 | Keins (Sicherung über Primary) | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| <a id="db-hrprd_dc2"></a>**HRPRD_DC2** | HRPRD | RAC | 19.25 | Physical Standby | exa04clu01 | HRPDB | 2,1 TB | 64 GB | PROD (DR) | Physical Standby ← HRPRD_DC1 | Keins (Sicherung über Primary) | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B02](../racks/DC2-B02.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa04dbadm01"></a>**exa04dbadm01** | DB Server | X9M-2 Database Server | [DC2-B02](../racks/DC2-B02.md#exa04dbadm01) | 16 | 10.10.4.11 | 10.10.4.21 | 10.20.4.11 | 10.30.4.11 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB | 4× 1,2 TB HDD | AK0904D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa04dbadm01) |
| <a id="exa04dbadm02"></a>**exa04dbadm02** | DB Server | X9M-2 Database Server | [DC2-B02](../racks/DC2-B02.md#exa04dbadm02) | 17 | 10.10.4.12 | 10.10.4.22 | 10.20.4.12 | 10.30.4.12 | 2× Intel Xeon 8358, 64 Kerne | 1024 GB | 4× 1,2 TB HDD | AK0904D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa04dbadm02) |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B02](../racks/DC2-B02.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa04celadm01"></a>**exa04celadm01** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [DC2-B02](../racks/DC2-B02.md#exa04celadm01) | 2-3 | 10.10.4.101 | 10.10.4.121 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0904C01 |
| <a id="exa04celadm02"></a>**exa04celadm02** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [DC2-B02](../racks/DC2-B02.md#exa04celadm02) | 4-5 | 10.10.4.102 | 10.10.4.122 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0904C02 |
| <a id="exa04celadm03"></a>**exa04celadm03** | Storage Cell | X9M-2 HC Storage Server (Eighth) | [DC2-B02](../racks/DC2-B02.md#exa04celadm03) | 6-7 | 10.10.4.103 | 10.10.4.123 | 2× Intel Xeon 8352Y, 32 Kerne | 768 GB | 6× 18 TB HDD, 2× 6,4 TB Flash | AK0904C03 |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B02](../racks/DC2-B02.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa04sw-rocea"></a>**exa04sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-B02](../racks/DC2-B02.md#exa04sw-rocea) | 20 | 10.10.4.51 | FDO24A01 | Leaf A, 100 Gb/s |
| <a id="exa04sw-adm"></a>**exa04sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC2-B02](../racks/DC2-B02.md#exa04sw-adm) | 21 | 10.10.4.50 | FDO24A03 | Managementnetz |
| <a id="exa04sw-roceb"></a>**exa04sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-B02](../racks/DC2-B02.md#exa04sw-roceb) | 22 | 10.10.4.52 | FDO24A02 | Leaf B, 100 Gb/s |
| <a id="exa04-pdua"></a>**exa04-pdua** | PDU | PDU 22 kW, 3-phasig | [DC2-B02](../racks/DC2-B02.md#exa04-pdua) | 0 | 10.10.4.61 |  | Stromkreis A |
| <a id="exa04-pdub"></a>**exa04-pdub** | PDU | PDU 22 kW, 3-phasig | [DC2-B02](../racks/DC2-B02.md#exa04-pdub) | 0 | 10.10.4.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa04) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B02](../racks/DC2-B02.md)

