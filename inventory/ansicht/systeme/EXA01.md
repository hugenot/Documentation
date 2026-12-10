[Rack-Ansicht](../README.md#rack-ansicht) › [DC1-A03](../racks/DC1-A03.md) › **EXA01**

# EXA01

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Quarter Rack HC (KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | ERP-Konsolidierung, virtualisiert (2 VM-Cluster) |
| Racks | [DC1-A03](../racks/DC1-A03.md) |
| Dokumentation | [Betriebshandbuch EXA01](https://confluence.corp.example/display/INFRA/EXA01) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa01clu01 · GI 23.6"]
    direction LR
    C1N1["exa01vm01clu01<br/>auf exa01dbadm01"]
    C1N2["exa01vm02clu01<br/>auf exa01dbadm02"]
  end
  C1 --> C1D1[("ERPPRD<br/>19.25 · RAC<br/>Primary")]
  subgraph C2["exa01clu02 · GI 23.6"]
    direction LR
    C2N1["exa01vm01clu02<br/>auf exa01dbadm01"]
    C2N2["exa01vm02clu02<br/>auf exa01dbadm02"]
  end
  C2 --> C2D1[("ERPTST<br/>19.25 · RAC<br/>Primary")]
  C2 --> C2D2[("ERPDEV<br/>23.6 · Single Instance<br/>Primary")]
  subgraph H["KVM-Hosts"]
    direction LR
    H1["exa01dbadm01<br/>DB Server"]
    H2["exa01dbadm02<br/>DB Server"]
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

### exa01clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa01clu01-scan.corp.example | 10.20.1.57, 10.20.1.58, 10.20.1.59 | 10.20.1.54, 10.20.1.55 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa01vm01clu01](#exa01vm01clu01) | exa01dbadm01 | [DC1-A03](../racks/DC1-A03.md#exa01dbadm01) | 16 | 10.20.1.51 | 48 vCPU | 512 GB |
| [exa01vm02clu01](#exa01vm02clu01) | exa01dbadm02 | [DC1-A03](../racks/DC1-A03.md#exa01dbadm02) | 17 | 10.20.1.52 | 48 vCPU | 512 GB |

Datenbanken: [ERPPRD](#db-erpprd)

### exa01clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa01clu02-scan.corp.example | 10.20.1.67, 10.20.1.68, 10.20.1.69 | 10.20.1.64, 10.20.1.65 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa01vm01clu02](#exa01vm01clu02) | exa01dbadm01 | [DC1-A03](../racks/DC1-A03.md#exa01dbadm01) | 16 | 10.20.1.61 | 24 vCPU | 256 GB |
| [exa01vm02clu02](#exa01vm02clu02) | exa01dbadm02 | [DC1-A03](../racks/DC1-A03.md#exa01dbadm02) | 17 | 10.20.1.62 | 24 vCPU | 256 GB |

Datenbanken: [ERPTST](#db-erptst), [ERPDEV](#db-erpdev)

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-erpprd"></a>**ERPPRD** | ERPPRD | RAC | 19.25 | Primary | exa01clu01 | ERPPDB | 12,6 TB | 256 GB | PROD | RMAN nach ZDLRA, L1 täglich | Team ERP | [Datenbankblatt ERPPRD](https://confluence.corp.example/display/DBA/ERPPRD) |
| <a id="db-erptst"></a>**ERPTST** | ERPTST | RAC | 19.25 | Primary | exa01clu02 | ERPPDB | 6,1 TB | 96 GB | TEST | RMAN nach ZDLRA, L1 täglich | Team ERP |  |
| <a id="db-erpdev"></a>**ERPDEV** | ERPDEV | Single Instance | 23.6 | Primary | exa01clu02 | ERPDEV1, ERPDEV2 | 1,4 TB | 48 GB | DEV | RMAN nach ZDLRA, L1 täglich | Team ERP |  |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa01dbadm01"></a>**exa01dbadm01** | DB Server | X11M Database Server | [DC1-A03](../racks/DC1-A03.md#exa01dbadm01) | 16 | 10.10.1.11 | 10.10.1.21 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1101D01 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/exa01dbadm01) |
| <a id="exa01dbadm02"></a>**exa01dbadm02** | DB Server | X11M Database Server | [DC1-A03](../racks/DC1-A03.md#exa01dbadm02) | 17 | 10.10.1.12 | 10.10.1.22 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1101D02 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/exa01dbadm02) |

- **exa01dbadm01**: [exa01vm01clu01](#exa01vm01clu01), [exa01vm01clu02](#exa01vm01clu02)
- **exa01dbadm02**: [exa01vm02clu01](#exa01vm02clu01), [exa01vm02clu02](#exa01vm02clu02)

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

## Virtuelle Maschinen (KVM)

| Hostname | Host | Mgmt IP | Client IP | Backup IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="exa01vm01clu01"></a>**exa01vm01clu01** | [exa01dbadm01](#exa01dbadm01) ([DC1-A03](../racks/DC1-A03.md#exa01dbadm01)) | 10.10.1.71 | 10.20.1.51 | 10.30.1.51 | 48 vCPU | 512 GB |
| <a id="exa01vm02clu01"></a>**exa01vm02clu01** | [exa01dbadm02](#exa01dbadm02) ([DC1-A03](../racks/DC1-A03.md#exa01dbadm02)) | 10.10.1.72 | 10.20.1.52 | 10.30.1.52 | 48 vCPU | 512 GB |
| <a id="exa01vm01clu02"></a>**exa01vm01clu02** | [exa01dbadm01](#exa01dbadm01) ([DC1-A03](../racks/DC1-A03.md#exa01dbadm01)) | 10.10.1.81 | 10.20.1.61 | 10.30.1.61 | 24 vCPU | 256 GB |
| <a id="exa01vm02clu02"></a>**exa01vm02clu02** | [exa01dbadm02](#exa01dbadm02) ([DC1-A03](../racks/DC1-A03.md#exa01dbadm02)) | 10.10.1.82 | 10.20.1.62 | 10.30.1.62 | 24 vCPU | 256 GB |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa01celadm01"></a>**exa01celadm01** | Storage Cell | X11M HC Storage Server | [DC1-A03](../racks/DC1-A03.md#exa01celadm01) | 2-3 | 10.10.1.101 | 10.10.1.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C01 |
| <a id="exa01celadm02"></a>**exa01celadm02** | Storage Cell | X11M HC Storage Server | [DC1-A03](../racks/DC1-A03.md#exa01celadm02) | 4-5 | 10.10.1.102 | 10.10.1.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C02 |
| <a id="exa01celadm03"></a>**exa01celadm03** | Storage Cell | X11M HC Storage Server | [DC1-A03](../racks/DC1-A03.md#exa01celadm03) | 6-7 | 10.10.1.103 | 10.10.1.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1101C03 |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa01sw-rocea"></a>**exa01sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A03](../racks/DC1-A03.md#exa01sw-rocea) | 20 | 10.10.1.51 | FDO21A01 | Leaf A, 100 Gb/s |
| <a id="exa01sw-adm"></a>**exa01sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC1-A03](../racks/DC1-A03.md#exa01sw-adm) | 21 | 10.10.1.50 | FDO21A03 | Managementnetz |
| <a id="exa01sw-roceb"></a>**exa01sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-A03](../racks/DC1-A03.md#exa01sw-roceb) | 22 | 10.10.1.52 | FDO21A02 | Leaf B, 100 Gb/s |
| <a id="exa01-pdua"></a>**exa01-pdua** | PDU | PDU 22 kW, 3-phasig | [DC1-A03](../racks/DC1-A03.md#exa01-pdua) | 0 | 10.10.1.61 |  | Stromkreis A |
| <a id="exa01-pdub"></a>**exa01-pdub** | PDU | PDU 22 kW, 3-phasig | [DC1-A03](../racks/DC1-A03.md#exa01-pdub) | 0 | 10.10.1.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-A03](../racks/DC1-A03.md)

