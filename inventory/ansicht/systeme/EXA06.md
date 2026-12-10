[Rack-Ansicht](../README.md#rack-ansicht) › [fi15](../racks/fi15.md) › **EXA06**

# EXA06

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Elastic EF (3 DB-Server, 3 EF Cells, KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Zahlungsverkehr, latenzkritisch, virtualisiert |
| Racks | [fi15](../racks/fi15.md) |
| Dokumentation | [Betriebshandbuch EXA06](https://confluence.corp.example/display/INFRA/EXA06) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi15clu01 · GI 23.6"]
    direction LR
    C1N1["fi15n01v01<br/>auf fi15n01"]
    C1N2["fi15n02v01<br/>auf fi15n02"]
    C1N3["fi15n03v01<br/>auf fi15n03"]
  end
  C1 --> C1D1[("PAYPRD<br/>23.6 · RAC<br/>Primary")]
  subgraph C2["fi15clu02 · GI 23.6"]
    direction LR
    C2N1["fi15n01v02<br/>auf fi15n01"]
    C2N2["fi15n02v02<br/>auf fi15n02"]
  end
  C2 --> C2D1[("PAYTST<br/>23.6 · RAC<br/>Primary")]
  subgraph H["KVM-Hosts"]
    direction LR
    H1["fi15n01<br/>DB Server"]
    H2["fi15n02<br/>DB Server"]
    H3["fi15n03<br/>DB Server"]
  end
  C1N1 -.- H1
  C1N2 -.- H2
  C1N3 -.- H3
  C2N1 -.- H1
  C2N2 -.- H2
  NET{{"RoCE 100 Gb/s"}}
  H --- NET
  S1["3× Storage Cell<br/>X11M EF Storage Server"]
  NET --- S1
```

## Cluster

### fi15clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi15clu01-scan.corp.example | 10.20.4.57, 10.20.4.58, 10.20.4.59 | 10.20.4.54, 10.20.4.55, 10.20.4.56 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi15n01v01](#fi15n01v01) | fi15n01 | [fi15](../racks/fi15.md#fi15n01) | 16 | 10.20.4.51 | 64 vCPU | 768 GB |
| [fi15n02v01](#fi15n02v01) | fi15n02 | [fi15](../racks/fi15.md#fi15n02) | 17 | 10.20.4.52 | 64 vCPU | 768 GB |
| [fi15n03v01](#fi15n03v01) | fi15n03 | [fi15](../racks/fi15.md#fi15n03) | 18 | 10.20.4.53 | 64 vCPU | 768 GB |

Datenbanken: [PAYPRD](#db-payprd)

### fi15clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi15clu02-scan.corp.example | 10.20.4.67, 10.20.4.68, 10.20.4.69 | 10.20.4.64, 10.20.4.65 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi15n01v02](#fi15n01v02) | fi15n01 | [fi15](../racks/fi15.md#fi15n01) | 16 | 10.20.4.61 | 16 vCPU | 192 GB |
| [fi15n02v02](#fi15n02v02) | fi15n02 | [fi15](../racks/fi15.md#fi15n02) | 17 | 10.20.4.62 | 16 vCPU | 192 GB |

Datenbanken: [PAYTST](#db-paytst)

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-payprd"></a>**PAYPRD** | PAYPRD | RAC | 23.6 | Primary | fi15clu01 | PAYPDB | 9,2 TB | 384 GB | PROD | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr | [Datenbankblatt PAYPRD](https://confluence.corp.example/display/DBA/PAYPRD) |
| <a id="db-paytst"></a>**PAYTST** | PAYTST | RAC | 23.6 | Primary | fi15clu02 | PAYPDB | 3,0 TB | 64 GB | TEST | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr |  |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi15n01"></a>**fi15n01** | DB Server | X11M Database Server | [fi15](../racks/fi15.md#fi15n01) | 16 | 10.10.4.11 | 10.10.4.21 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1104D01 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/fi15n01) |
| <a id="fi15n02"></a>**fi15n02** | DB Server | X11M Database Server | [fi15](../racks/fi15.md#fi15n02) | 17 | 10.10.4.12 | 10.10.4.22 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1104D02 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/fi15n02) |
| <a id="fi15n03"></a>**fi15n03** | DB Server | X11M Database Server | [fi15](../racks/fi15.md#fi15n03) | 18 | 10.10.4.13 | 10.10.4.23 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1104D03 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/fi15n03) |

- **fi15n01**: [fi15n01v01](#fi15n01v01), [fi15n01v02](#fi15n01v02)
- **fi15n02**: [fi15n02v01](#fi15n02v01), [fi15n02v02](#fi15n02v02)
- **fi15n03**: [fi15n03v01](#fi15n03v01)

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

## Virtuelle Maschinen (KVM)

| Hostname | Host | Mgmt IP | Client IP | Backup IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="fi15n01v01"></a>**fi15n01v01** | [fi15n01](#fi15n01) ([fi15](../racks/fi15.md#fi15n01)) | 10.10.4.71 | 10.20.4.51 | 10.30.4.51 | 64 vCPU | 768 GB |
| <a id="fi15n02v01"></a>**fi15n02v01** | [fi15n02](#fi15n02) ([fi15](../racks/fi15.md#fi15n02)) | 10.10.4.72 | 10.20.4.52 | 10.30.4.52 | 64 vCPU | 768 GB |
| <a id="fi15n03v01"></a>**fi15n03v01** | [fi15n03](#fi15n03) ([fi15](../racks/fi15.md#fi15n03)) | 10.10.4.73 | 10.20.4.53 | 10.30.4.53 | 64 vCPU | 768 GB |
| <a id="fi15n01v02"></a>**fi15n01v02** | [fi15n01](#fi15n01) ([fi15](../racks/fi15.md#fi15n01)) | 10.10.4.81 | 10.20.4.61 | 10.30.4.61 | 16 vCPU | 192 GB |
| <a id="fi15n02v02"></a>**fi15n02v02** | [fi15n02](#fi15n02) ([fi15](../racks/fi15.md#fi15n02)) | 10.10.4.82 | 10.20.4.62 | 10.30.4.62 | 16 vCPU | 192 GB |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi15c01"></a>**fi15c01** | Storage Cell | X11M EF Storage Server | [fi15](../racks/fi15.md#fi15c01) | 2-3 | 10.10.4.101 | 10.10.4.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1104C01 |
| <a id="fi15c02"></a>**fi15c02** | Storage Cell | X11M EF Storage Server | [fi15](../racks/fi15.md#fi15c02) | 4-5 | 10.10.4.102 | 10.10.4.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1104C02 |
| <a id="fi15c03"></a>**fi15c03** | Storage Cell | X11M EF Storage Server | [fi15](../racks/fi15.md#fi15c03) | 6-7 | 10.10.4.103 | 10.10.4.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1104C03 |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi15sw-rocea01"></a>**fi15sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi15](../racks/fi15.md#fi15sw-rocea01) | 20 | 10.10.4.51 | FDO24A01 | Leaf A, 100 Gb/s |
| <a id="fi15sw-adm01"></a>**fi15sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi15](../racks/fi15.md#fi15sw-adm01) | 21 | 10.10.4.50 | FDO24A03 | Managementnetz |
| <a id="fi15sw-roceb01"></a>**fi15sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi15](../racks/fi15.md#fi15sw-roceb01) | 22 | 10.10.4.52 | FDO24A02 | Leaf B, 100 Gb/s |
| <a id="fi15pdu-a"></a>**fi15pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi15](../racks/fi15.md#fi15pdu-a) | 0 | 10.10.4.61 |  | Stromkreis A |
| <a id="fi15pdu-b"></a>**fi15pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi15](../racks/fi15.md#fi15pdu-b) | 0 | 10.10.4.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi15](../racks/fi15.md)

