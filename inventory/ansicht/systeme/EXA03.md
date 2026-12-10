[Rack-Ansicht](../README.md#rack-ansicht) › [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md) › **EXA03**

# EXA03

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X10M, Full Rack HC + ZFS ZS9-2 |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Data Warehouse und Billing; ZFS als Backup-Ziel |
| Racks | [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md) |
| Dokumentation | [Betriebshandbuch EXA03](https://confluence.corp.example/display/INFRA/EXA03) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa03clu01 · GI 23.6"]
    direction LR
    C1N1["exa03dbadm01<br/>10.20.3.11"]
    C1N2["exa03dbadm02<br/>10.20.3.12"]
    C1N3["exa03dbadm03<br/>10.20.3.13"]
    C1N4["exa03dbadm04<br/>10.20.3.14"]
    C1N5["exa03dbadm05<br/>10.20.3.15"]
    C1N6["exa03dbadm06<br/>10.20.3.16"]
    C1N7["exa03dbadm07<br/>10.20.3.17"]
    C1N8["exa03dbadm08<br/>10.20.3.18"]
  end
  C1 --> C1D1[("DWHPRD_DC1<br/>23.6 · RAC<br/>Primary")]
  C1 --> C1D2[("BILLPRD_DC1<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("LOGPRD<br/>23.6 · RAC<br/>Primary")]
  C1 --> C1D4[("ANAPRD<br/>23.6 · RAC<br/>Primary")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["14× Storage Cell<br/>X10M HC Storage Server"]
  NET --- S1
  S2["2× ZFS Controller<br/>Oracle ZFS Storage ZS9-2 HE"]
  C1 -. Backup .-> S2
  S3["4× Disk Shelf<br/>Oracle DE3-24C (24× 18 TB HDD)"]
  S2 --- S3
```

## Cluster

### exa03clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa03clu01-scan.corp.example | 10.20.3.31, 10.20.3.32, 10.20.3.33 | 10.20.3.21, 10.20.3.22, 10.20.3.23, 10.20.3.24, 10.20.3.25, 10.20.3.26, 10.20.3.27, 10.20.3.28 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa03dbadm01](#exa03dbadm01) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm01) | 33 | 10.20.3.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm02](#exa03dbadm02) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm02) | 34 | 10.20.3.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm03](#exa03dbadm03) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm03) | 35 | 10.20.3.13 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm04](#exa03dbadm04) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm04) | 36 | 10.20.3.14 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm05](#exa03dbadm05) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm05) | 37 | 10.20.3.15 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm06](#exa03dbadm06) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm06) | 38 | 10.20.3.16 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm07](#exa03dbadm07) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm07) | 39 | 10.20.3.17 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |
| [exa03dbadm08](#exa03dbadm08) |  | [DC1-A05](../racks/DC1-A05.md#exa03dbadm08) | 40 | 10.20.3.18 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB |

Datenbanken: [DWHPRD_DC1](#db-dwhprd_dc1), [BILLPRD_DC1](#db-billprd_dc1), [LOGPRD](#db-logprd), [ANAPRD](#db-anaprd)

[↑ Seitenanfang](#exa03) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-dwhprd_dc1"></a>**DWHPRD_DC1** | DWHPRD | RAC | 23.6 | Primary | exa03clu01 | DWHPDB | 186,0 TB | 1024 GB | PROD |  | RMAN auf ZFS, L1 täglich | Team BI | [Datenbankblatt DWHPRD](https://confluence.corp.example/display/DBA/DWHPRD) |
| <a id="db-billprd_dc1"></a>**BILLPRD_DC1** | BILLPRD | RAC | 19.25 | Primary | exa03clu01 | BILLPDB | 24,3 TB | 512 GB | PROD | Primary → BILLPRD_DC2 | RMAN auf ZFS, L1 täglich | Team Billing | [Datenbankblatt BILLPRD](https://confluence.corp.example/display/DBA/BILLPRD) |
| <a id="db-logprd"></a>**LOGPRD** | LOGPRD | RAC | 23.6 | Primary | exa03clu01 | LOGPDB | 61,7 TB | 256 GB | PROD |  | RMAN auf ZFS, L1 täglich | Team Plattform | [Datenbankblatt LOGPRD](https://confluence.corp.example/display/DBA/LOGPRD) |
| <a id="db-anaprd"></a>**ANAPRD** | ANAPRD | RAC | 23.6 | Primary | exa03clu01 | ANAPDB1, ANAPDB2 | 33,5 TB | 512 GB | PROD |  | RMAN auf ZFS, L1 täglich | Team BI | [Datenbankblatt ANAPRD](https://confluence.corp.example/display/DBA/ANAPRD) |

[↑ Seitenanfang](#exa03) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa03dbadm01"></a>**exa03dbadm01** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm01) | 33 | 10.10.3.11 | 10.10.3.21 | 10.20.3.11 | 10.30.3.11 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D01 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm01) |
| <a id="exa03dbadm02"></a>**exa03dbadm02** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm02) | 34 | 10.10.3.12 | 10.10.3.22 | 10.20.3.12 | 10.30.3.12 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D02 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm02) |
| <a id="exa03dbadm03"></a>**exa03dbadm03** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm03) | 35 | 10.10.3.13 | 10.10.3.23 | 10.20.3.13 | 10.30.3.13 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D03 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm03) |
| <a id="exa03dbadm04"></a>**exa03dbadm04** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm04) | 36 | 10.10.3.14 | 10.10.3.24 | 10.20.3.14 | 10.30.3.14 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D04 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm04) |
| <a id="exa03dbadm05"></a>**exa03dbadm05** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm05) | 37 | 10.10.3.15 | 10.10.3.25 | 10.20.3.15 | 10.30.3.15 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D05 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm05) |
| <a id="exa03dbadm06"></a>**exa03dbadm06** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm06) | 38 | 10.10.3.16 | 10.10.3.26 | 10.20.3.16 | 10.30.3.16 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D06 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm06) |
| <a id="exa03dbadm07"></a>**exa03dbadm07** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm07) | 39 | 10.10.3.17 | 10.10.3.27 | 10.20.3.17 | 10.30.3.17 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D07 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm07) |
| <a id="exa03dbadm08"></a>**exa03dbadm08** | DB Server | X10M Database Server | [DC1-A05](../racks/DC1-A05.md#exa03dbadm08) | 40 | 10.10.3.18 | 10.10.3.28 | 10.20.3.18 | 10.30.3.18 | 2× AMD EPYC 9J14, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1003D08 | [Serverblatt](https://confluence.corp.example/display/INFRA/exa03dbadm08) |

[↑ Seitenanfang](#exa03) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa03celadm01"></a>**exa03celadm01** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm01) | 2-3 | 10.10.3.101 | 10.10.3.121 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C01 |  |  |
| <a id="exa03celadm02"></a>**exa03celadm02** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm02) | 4-5 | 10.10.3.102 | 10.10.3.122 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C02 |  |  |
| <a id="exa03celadm03"></a>**exa03celadm03** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm03) | 6-7 | 10.10.3.103 | 10.10.3.123 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C03 |  |  |
| <a id="exa03celadm04"></a>**exa03celadm04** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm04) | 8-9 | 10.10.3.104 | 10.10.3.124 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C04 |  |  |
| <a id="exa03celadm05"></a>**exa03celadm05** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm05) | 10-11 | 10.10.3.105 | 10.10.3.125 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C05 |  |  |
| <a id="exa03celadm06"></a>**exa03celadm06** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm06) | 12-13 | 10.10.3.106 | 10.10.3.126 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C06 |  |  |
| <a id="exa03celadm07"></a>**exa03celadm07** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm07) | 14-15 | 10.10.3.107 | 10.10.3.127 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C07 |  |  |
| <a id="exa03celadm08"></a>**exa03celadm08** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm08) | 16-17 | 10.10.3.108 | 10.10.3.128 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C08 |  |  |
| <a id="exa03celadm09"></a>**exa03celadm09** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm09) | 18-19 | 10.10.3.109 | 10.10.3.129 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C09 |  |  |
| <a id="exa03celadm10"></a>**exa03celadm10** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm10) | 23-24 | 10.10.3.110 | 10.10.3.130 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C10 |  |  |
| <a id="exa03celadm11"></a>**exa03celadm11** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm11) | 25-26 | 10.10.3.111 | 10.10.3.131 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C11 |  |  |
| <a id="exa03celadm12"></a>**exa03celadm12** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm12) | 27-28 | 10.10.3.112 | 10.10.3.132 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C12 |  |  |
| <a id="exa03celadm13"></a>**exa03celadm13** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm13) | 29-30 | 10.10.3.113 | 10.10.3.133 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C13 |  |  |
| <a id="exa03celadm14"></a>**exa03celadm14** | Storage Cell | X10M HC Storage Server | [DC1-A05](../racks/DC1-A05.md#exa03celadm14) | 31-32 | 10.10.3.114 | 10.10.3.134 | 2× AMD EPYC 9334, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1003C14 |  |  |
| <a id="exa03zfs01"></a>**exa03zfs01** | ZFS Controller | Oracle ZFS Storage ZS9-2 HE | [DC1-A06](../racks/DC1-A06.md#exa03zfs01) | 20-21 |  | 10.10.3.141 |  |  |  | ZS93C01 | Cluster-Knoten 1, Client 10.20.3.141 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/exa03zfs) |
| <a id="exa03zfs02"></a>**exa03zfs02** | ZFS Controller | Oracle ZFS Storage ZS9-2 HE | [DC1-A06](../racks/DC1-A06.md#exa03zfs02) | 22-23 |  | 10.10.3.142 |  |  |  | ZS93C02 | Cluster-Knoten 2, Client 10.20.3.142 | [ZFS-Betriebshandbuch](https://confluence.corp.example/display/INFRA/exa03zfs) |
| <a id="exa03zfs-shelf01"></a>**exa03zfs-shelf01** | Disk Shelf | Oracle DE3-24C (24× 18 TB HDD) | [DC1-A06](../racks/DC1-A06.md#exa03zfs-shelf01) | 2-5 |  |  |  |  |  | DE33S01 | SAS an beide Controller |  |
| <a id="exa03zfs-shelf02"></a>**exa03zfs-shelf02** | Disk Shelf | Oracle DE3-24C (24× 18 TB HDD) | [DC1-A06](../racks/DC1-A06.md#exa03zfs-shelf02) | 6-9 |  |  |  |  |  | DE33S02 | SAS an beide Controller |  |
| <a id="exa03zfs-shelf03"></a>**exa03zfs-shelf03** | Disk Shelf | Oracle DE3-24C (24× 18 TB HDD) | [DC1-A06](../racks/DC1-A06.md#exa03zfs-shelf03) | 10-13 |  |  |  |  |  | DE33S03 | SAS an beide Controller |  |
| <a id="exa03zfs-shelf04"></a>**exa03zfs-shelf04** | Disk Shelf | Oracle DE3-24C (24× 18 TB HDD) | [DC1-A06](../racks/DC1-A06.md#exa03zfs-shelf04) | 14-17 |  |  |  |  |  | DE33S04 | SAS an beide Controller |  |

[↑ Seitenanfang](#exa03) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa03sw-rocea"></a>**exa03sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A05](../racks/DC1-A05.md#exa03sw-rocea) | 20 | 10.10.3.51 | FDO23A01 | Leaf A, 100 Gb/s |
| <a id="exa03sw-adm"></a>**exa03sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC1-A05](../racks/DC1-A05.md#exa03sw-adm) | 21 | 10.10.3.50 | FDO23A03 | Managementnetz |
| <a id="exa03sw-roceb"></a>**exa03sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A05](../racks/DC1-A05.md#exa03sw-roceb) | 22 | 10.10.3.52 | FDO23A02 | Leaf B, 100 Gb/s |
| <a id="exa03-pdua"></a>**exa03-pdua** | PDU | PDU 22 kW, 3-phasig | [DC1-A05](../racks/DC1-A05.md#exa03-pdua) | 0 | 10.10.3.61 |  | Stromkreis A |
| <a id="exa03-pdub"></a>**exa03-pdub** | PDU | PDU 22 kW, 3-phasig | [DC1-A05](../racks/DC1-A05.md#exa03-pdub) | 0 | 10.10.3.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa03) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A05](../racks/DC1-A05.md), [DC1-A06](../racks/DC1-A06.md)

