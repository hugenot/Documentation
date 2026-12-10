[Rack-Ansicht](../README.md#rack-ansicht) › [fi11](../racks/fi11.md) › **EXA01**

# EXA01

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Quarter Rack HC (KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | ERP-Konsolidierung, virtualisiert (2 VM-Cluster) |
| Racks | [fi11](../racks/fi11.md) |
| Dokumentation | [Betriebshandbuch EXA01](https://confluence.corp.example/display/INFRA/EXA01) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi11clu01 · GI 23.6"]
    direction LR
    C1N1["fi11n01v01<br/>auf fi11n01"]
    C1N2["fi11n02v01<br/>auf fi11n02"]
  end
  C1 --> C1D1[("ERPPRD<br/>19.25 · RAC<br/>Primary")]
  subgraph C2["fi11clu02 · GI 23.6"]
    direction LR
    C2N1["fi11n01v02<br/>auf fi11n01"]
    C2N2["fi11n02v02<br/>auf fi11n02"]
  end
  C2 --> C2D1[("ERPTST<br/>19.25 · RAC<br/>Primary")]
  C2 --> C2D2[("ERPDEV<br/>23.6 · Single Instance<br/>Primary")]
  subgraph H["KVM-Hosts"]
    direction LR
    H1["fi11n01<br/>DB Server"]
    H2["fi11n02<br/>DB Server"]
  end
  C1N1 -.- H1
  C1N2 -.- H2
  C2N1 -.- H1
  C2N2 -.- H2
  NET{{"RoCE 100 Gb/s"}}
  H --- NET
  S1["3× Storage Cell<br/>X11M HC Storage Server"]
  NET --- S1
```

## Cluster

### fi11clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi11clu01-scan.corp.example | 10.20.1.57, 10.20.1.58, 10.20.1.59 | 10.20.1.54, 10.20.1.55 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi11n01v01](#fi11n01v01) | fi11n01 | [fi11](../racks/fi11.md#fi11n01) | 16 | 10.20.1.51 | 48 vCPU | 512 GB |
| [fi11n02v01](#fi11n02v01) | fi11n02 | [fi11](../racks/fi11.md#fi11n02) | 17 | 10.20.1.52 | 48 vCPU | 512 GB |

Datenbanken: [ERPPRD](#db-erpprd)

### fi11clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi11clu02-scan.corp.example | 10.20.1.67, 10.20.1.68, 10.20.1.69 | 10.20.1.64, 10.20.1.65 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi11n01v02](#fi11n01v02) | fi11n01 | [fi11](../racks/fi11.md#fi11n01) | 16 | 10.20.1.61 | 24 vCPU | 256 GB |
| [fi11n02v02](#fi11n02v02) | fi11n02 | [fi11](../racks/fi11.md#fi11n02) | 17 | 10.20.1.62 | 24 vCPU | 256 GB |

Datenbanken: [ERPTST](#db-erptst), [ERPDEV](#db-erpdev)

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-erpprd"></a>**ERPPRD** | ERPPRD | RAC | 19.25 | Primary | fi11clu01 | ERPPDB | 12,6 TB | 256 GB | PROD | RMAN nach ZDLRA, L1 täglich | Team ERP | [Datenbankblatt ERPPRD](https://confluence.corp.example/display/DBA/ERPPRD) |
| <a id="db-erptst"></a>**ERPTST** | ERPTST | RAC | 19.25 | Primary | fi11clu02 | ERPPDB | 6,1 TB | 96 GB | TEST | RMAN nach ZDLRA, L1 täglich | Team ERP |  |
| <a id="db-erpdev"></a>**ERPDEV** | ERPDEV | Single Instance | 23.6 | Primary | fi11clu02 | ERPDEV1, ERPDEV2 | 1,4 TB | 48 GB | DEV | RMAN nach ZDLRA, L1 täglich | Team ERP |  |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi11n01"></a>**fi11n01** | DB Server | X11M Database Server | [fi11](../racks/fi11.md#fi11n01) | 16 | 10.10.1.11 | 10.10.1.21 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1101D01 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/fi11n01) |
| <a id="fi11n02"></a>**fi11n02** | DB Server | X11M Database Server | [fi11](../racks/fi11.md#fi11n02) | 17 | 10.10.1.12 | 10.10.1.22 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1101D02 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/fi11n02) |

- **fi11n01**: [fi11n01v01](#fi11n01v01), [fi11n01v02](#fi11n01v02)
- **fi11n02**: [fi11n02v01](#fi11n02v01), [fi11n02v02](#fi11n02v02)

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

## Virtuelle Maschinen (KVM)

| Hostname | Host | Mgmt IP | Client IP | Backup IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="fi11n01v01"></a>**fi11n01v01** | [fi11n01](#fi11n01) ([fi11](../racks/fi11.md#fi11n01)) | 10.10.1.71 | 10.20.1.51 | 10.30.1.51 | 48 vCPU | 512 GB |
| <a id="fi11n02v01"></a>**fi11n02v01** | [fi11n02](#fi11n02) ([fi11](../racks/fi11.md#fi11n02)) | 10.10.1.72 | 10.20.1.52 | 10.30.1.52 | 48 vCPU | 512 GB |
| <a id="fi11n01v02"></a>**fi11n01v02** | [fi11n01](#fi11n01) ([fi11](../racks/fi11.md#fi11n01)) | 10.10.1.81 | 10.20.1.61 | 10.30.1.61 | 24 vCPU | 256 GB |
| <a id="fi11n02v02"></a>**fi11n02v02** | [fi11n02](#fi11n02) ([fi11](../racks/fi11.md#fi11n02)) | 10.10.1.82 | 10.20.1.62 | 10.30.1.62 | 24 vCPU | 256 GB |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi11c01"></a>**fi11c01** | Storage Cell | X11M HC Storage Server | [fi11](../racks/fi11.md#fi11c01) | 2-3 | 10.10.1.101 | 10.10.1.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C01 |
| <a id="fi11c02"></a>**fi11c02** | Storage Cell | X11M HC Storage Server | [fi11](../racks/fi11.md#fi11c02) | 4-5 | 10.10.1.102 | 10.10.1.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C02 |
| <a id="fi11c03"></a>**fi11c03** | Storage Cell | X11M HC Storage Server | [fi11](../racks/fi11.md#fi11c03) | 6-7 | 10.10.1.103 | 10.10.1.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C03 |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi11sw-rocea01"></a>**fi11sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi11](../racks/fi11.md#fi11sw-rocea01) | 20 | 10.10.1.51 | FDO21A01 | Leaf A, 100 Gb/s |
| <a id="fi11sw-adm01"></a>**fi11sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi11](../racks/fi11.md#fi11sw-adm01) | 21 | 10.10.1.50 | FDO21A03 | Managementnetz |
| <a id="fi11sw-roceb01"></a>**fi11sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi11](../racks/fi11.md#fi11sw-roceb01) | 22 | 10.10.1.52 | FDO21A02 | Leaf B, 100 Gb/s |
| <a id="fi11pdu-a"></a>**fi11pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi11](../racks/fi11.md#fi11pdu-a) | 0 | 10.10.1.61 |  | Stromkreis A |
| <a id="fi11pdu-b"></a>**fi11pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi11](../racks/fi11.md#fi11pdu-b) | 0 | 10.10.1.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi11](../racks/fi11.md)

