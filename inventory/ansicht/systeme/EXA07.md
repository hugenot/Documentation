[Rack-Ansicht](../README.md#rack-ansicht) › [fi23](../racks/fi23.md) › **EXA07**

# EXA07

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X10M, Quarter Rack HC + ZFS ZS9-2 MR im Rack |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Entwicklung und Test; ZFS für Snapshots und Klone |
| Racks | [fi23](../racks/fi23.md) |
| Dokumentation | [Betriebshandbuch EXA07](https://confluence.corp.example/display/INFRA/EXA07) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi23clu01 · GI 23.6"]
    direction LR
    C1N1["fi23n01<br/>10.20.7.11"]
    C1N2["fi23n02<br/>10.20.7.12"]
  end
  C1 --> C1D1[("APPDEV<br/>23.6 · RAC<br/>Primary")]
  C1 --> C1D2[("APPTST<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("QADB<br/>19.25 · Single Instance<br/>Primary")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["3× Storage Cell<br/>X10M HC Storage Server"]
  NET --- S1
  S2["2× ZFS Controller<br/>Oracle ZFS Storage ZS9-2 MR"]
  C1 -. Backup .-> S2
  S3["2× Disk Shelf<br/>Oracle DE3-24P (24× 3,84 TB SSD)"]
  S2 --- S3
```

## Cluster

### fi23clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi23clu01-scan.corp.example | 10.20.7.31, 10.20.7.32, 10.20.7.33 | 10.20.7.21, 10.20.7.22 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi23n01](#fi23n01) |  | [fi23](../racks/fi23.md#fi23n01) | 16 | 10.20.7.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [fi23n02](#fi23n02) |  | [fi23](../racks/fi23.md#fi23n02) | 17 | 10.20.7.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |

Datenbanken: [APPDEV](#db-appdev), [APPTST](#db-apptst), [QADB](#db-qadb)

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi23](../racks/fi23.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-appdev"></a>**APPDEV** | APPDEV | RAC | 23.6 | Primary | fi23clu01 | APP1, APP2, APP3 | 4,2 TB | 64 GB | DEV | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| <a id="db-apptst"></a>**APPTST** | APPTST | RAC | 19.25 | Primary | fi23clu01 | APP1 | 5,0 TB | 96 GB | TEST | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| <a id="db-qadb"></a>**QADB** | QADB | Single Instance | 19.25 | Primary | fi23clu01 | QA1, QA2 | 2,2 TB | 48 GB | PROD | RMAN auf ZFS, L1 täglich | Team QA | [Datenbankblatt QADB](https://confluence.corp.example/display/DBA/QADB) |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi23](../racks/fi23.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi23n01"></a>**fi23n01** | DB Server | X10M Database Server | [fi23](../racks/fi23.md#fi23n01) | 16 | 10.10.7.11 | 10.10.7.21 | 10.20.7.11 | 10.30.7.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1007D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi23n01) |
| <a id="fi23n02"></a>**fi23n02** | DB Server | X10M Database Server | [fi23](../racks/fi23.md#fi23n02) | 17 | 10.10.7.12 | 10.10.7.22 | 10.20.7.12 | 10.30.7.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1007D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi23n02) |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi23](../racks/fi23.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi23c01"></a>**fi23c01** | Storage Cell | X10M HC Storage Server | [fi23](../racks/fi23.md#fi23c01) | 2-3 | 10.10.7.101 | 10.10.7.121 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C01 |  |  |
| <a id="fi23c02"></a>**fi23c02** | Storage Cell | X10M HC Storage Server | [fi23](../racks/fi23.md#fi23c02) | 4-5 | 10.10.7.102 | 10.10.7.122 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C02 |  |  |
| <a id="fi23c03"></a>**fi23c03** | Storage Cell | X10M HC Storage Server | [fi23](../racks/fi23.md#fi23c03) | 6-7 | 10.10.7.103 | 10.10.7.123 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C03 |  |  |
| <a id="fi23zfs01"></a>**fi23zfs01** | ZFS Controller | Oracle ZFS Storage ZS9-2 MR | [fi23](../racks/fi23.md#fi23zfs01) | 24-25 |  | 10.10.7.141 |  |  |  | ZS97C01 | Cluster-Knoten 1 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/fi23zfs) |
| <a id="fi23zfs02"></a>**fi23zfs02** | ZFS Controller | Oracle ZFS Storage ZS9-2 MR | [fi23](../racks/fi23.md#fi23zfs02) | 26-27 |  | 10.10.7.142 |  |  |  | ZS97C02 | Cluster-Knoten 2 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/fi23zfs) |
| <a id="fi23zfs-shelf01"></a>**fi23zfs-shelf01** | Disk Shelf | Oracle DE3-24P (24× 3,84 TB SSD) | [fi23](../racks/fi23.md#fi23zfs-shelf01) | 28-29 |  |  |  |  |  | DE37S01 | SAS an beide Controller |  |
| <a id="fi23zfs-shelf02"></a>**fi23zfs-shelf02** | Disk Shelf | Oracle DE3-24P (24× 3,84 TB SSD) | [fi23](../racks/fi23.md#fi23zfs-shelf02) | 30-31 |  |  |  |  |  | DE37S02 | SAS an beide Controller |  |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi23](../racks/fi23.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi23sw-rocea01"></a>**fi23sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi23](../racks/fi23.md#fi23sw-rocea01) | 20 | 10.10.7.51 | FDO27A01 | Leaf A, 100 Gb/s |
| <a id="fi23sw-adm01"></a>**fi23sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi23](../racks/fi23.md#fi23sw-adm01) | 21 | 10.10.7.50 | FDO27A03 | Managementnetz |
| <a id="fi23sw-roceb01"></a>**fi23sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi23](../racks/fi23.md#fi23sw-roceb01) | 22 | 10.10.7.52 | FDO27A02 | Leaf B, 100 Gb/s |
| <a id="fi23pdu-a"></a>**fi23pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi23](../racks/fi23.md#fi23pdu-a) | 0 | 10.10.7.61 |  | Stromkreis A |
| <a id="fi23pdu-b"></a>**fi23pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi23](../racks/fi23.md#fi23pdu-b) | 0 | 10.10.7.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi23](../racks/fi23.md)

