[Rack-Ansicht](../README.md#rack-ansicht) › [DC2-A04](../racks/DC2-A04.md) › **EXA07**

# EXA07

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X10M, Quarter Rack HC + ZFS ZS9-2 MR im Rack |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Entwicklung und Test; ZFS für Snapshots und Klone |
| Racks | [DC2-A04](../racks/DC2-A04.md) |
| Dokumentation | [Betriebshandbuch EXA07](https://confluence.corp.example/display/INFRA/EXA07) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa07clu01 · GI 23.6"]
    direction LR
    C1N1["exa07dbadm01<br/>10.20.7.11"]
    C1N2["exa07dbadm02<br/>10.20.7.12"]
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

### exa07clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa07clu01-scan.corp.example | 10.20.7.31, 10.20.7.32, 10.20.7.33 | 10.20.7.21, 10.20.7.22 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa07dbadm01](#exa07dbadm01) |  | [DC2-A04](../racks/DC2-A04.md#exa07dbadm01) | 16 | 10.20.7.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa07dbadm02](#exa07dbadm02) |  | [DC2-A04](../racks/DC2-A04.md#exa07dbadm02) | 17 | 10.20.7.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |

Datenbanken: [APPDEV](#db-appdev), [APPTST](#db-apptst), [QADB](#db-qadb)

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-A04](../racks/DC2-A04.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-appdev"></a>**APPDEV** | APPDEV | RAC | 23.6 | Primary | exa07clu01 | APP1, APP2, APP3 | 4,2 TB | 64 GB | DEV | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| <a id="db-apptst"></a>**APPTST** | APPTST | RAC | 19.25 | Primary | exa07clu01 | APP1 | 5,0 TB | 96 GB | TEST | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| <a id="db-qadb"></a>**QADB** | QADB | Single Instance | 19.25 | Primary | exa07clu01 | QA1, QA2 | 2,2 TB | 48 GB | PROD | RMAN auf ZFS, L1 täglich | Team QA | [Datenbankblatt QADB](https://confluence.corp.example/display/DBA/QADB) |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-A04](../racks/DC2-A04.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa07dbadm01"></a>**exa07dbadm01** | DB Server | X10M Database Server | [DC2-A04](../racks/DC2-A04.md#exa07dbadm01) | 16 | 10.10.7.11 | 10.10.7.21 | 10.20.7.11 | 10.30.7.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1007D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa07dbadm01) |
| <a id="exa07dbadm02"></a>**exa07dbadm02** | DB Server | X10M Database Server | [DC2-A04](../racks/DC2-A04.md#exa07dbadm02) | 17 | 10.10.7.12 | 10.10.7.22 | 10.20.7.12 | 10.30.7.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1007D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa07dbadm02) |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-A04](../racks/DC2-A04.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa07celadm01"></a>**exa07celadm01** | Storage Cell | X10M HC Storage Server | [DC2-A04](../racks/DC2-A04.md#exa07celadm01) | 2-3 | 10.10.7.101 | 10.10.7.121 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C01 |  |  |
| <a id="exa07celadm02"></a>**exa07celadm02** | Storage Cell | X10M HC Storage Server | [DC2-A04](../racks/DC2-A04.md#exa07celadm02) | 4-5 | 10.10.7.102 | 10.10.7.122 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C02 |  |  |
| <a id="exa07celadm03"></a>**exa07celadm03** | Storage Cell | X10M HC Storage Server | [DC2-A04](../racks/DC2-A04.md#exa07celadm03) | 6-7 | 10.10.7.103 | 10.10.7.123 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1007C03 |  |  |
| <a id="exa07zfs01"></a>**exa07zfs01** | ZFS Controller | Oracle ZFS Storage ZS9-2 MR | [DC2-A04](../racks/DC2-A04.md#exa07zfs01) | 24-25 |  | 10.10.7.141 |  |  |  | ZS97C01 | Cluster-Knoten 1, Client 10.20.7.141 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/exa07zfs) |
| <a id="exa07zfs02"></a>**exa07zfs02** | ZFS Controller | Oracle ZFS Storage ZS9-2 MR | [DC2-A04](../racks/DC2-A04.md#exa07zfs02) | 26-27 |  | 10.10.7.142 |  |  |  | ZS97C02 | Cluster-Knoten 2, Client 10.20.7.142 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/exa07zfs) |
| <a id="exa07zfs-shelf01"></a>**exa07zfs-shelf01** | Disk Shelf | Oracle DE3-24P (24× 3,84 TB SSD) | [DC2-A04](../racks/DC2-A04.md#exa07zfs-shelf01) | 28-29 |  |  |  |  |  | DE37S01 | SAS an beide Controller |  |
| <a id="exa07zfs-shelf02"></a>**exa07zfs-shelf02** | Disk Shelf | Oracle DE3-24P (24× 3,84 TB SSD) | [DC2-A04](../racks/DC2-A04.md#exa07zfs-shelf02) | 30-31 |  |  |  |  |  | DE37S02 | SAS an beide Controller |  |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-A04](../racks/DC2-A04.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa07sw-rocea"></a>**exa07sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-A04](../racks/DC2-A04.md#exa07sw-rocea) | 20 | 10.10.7.51 | FDO27A01 | Leaf A, 100 Gb/s |
| <a id="exa07sw-adm"></a>**exa07sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC2-A04](../racks/DC2-A04.md#exa07sw-adm) | 21 | 10.10.7.50 | FDO27A03 | Managementnetz |
| <a id="exa07sw-roceb"></a>**exa07sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC2-A04](../racks/DC2-A04.md#exa07sw-roceb) | 22 | 10.10.7.52 | FDO27A02 | Leaf B, 100 Gb/s |
| <a id="exa07-pdua"></a>**exa07-pdua** | PDU | PDU 22 kW, 3-phasig | [DC2-A04](../racks/DC2-A04.md#exa07-pdua) | 0 | 10.10.7.61 |  | Stromkreis A |
| <a id="exa07-pdub"></a>**exa07-pdub** | PDU | PDU 22 kW, 3-phasig | [DC2-A04](../racks/DC2-A04.md#exa07-pdub) | 0 | 10.10.7.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa07) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-A04](../racks/DC2-A04.md)

