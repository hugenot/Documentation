[Rack-Ansicht](../README.md#rack-ansicht) › [DC1-B03](../racks/DC1-B03.md) › **EXA06**

# EXA06

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Elastic EF (3 DB-Server, 3 EF Cells, KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Rolle | Zahlungsverkehr, latenzkritisch, virtualisiert |
| Racks | [DC1-B03](../racks/DC1-B03.md) |
| Dokumentation | [Betriebshandbuch EXA06](https://confluence.corp.example/display/INFRA/EXA06) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["exa06clu01 · GI 23.6"]
    direction LR
    C1N1["exa06vm01clu01<br/>auf exa06dbadm01"]
    C1N2["exa06vm02clu01<br/>auf exa06dbadm02"]
    C1N3["exa06vm03clu01<br/>auf exa06dbadm03"]
  end
  C1 --> C1D1[("PAYPRD<br/>23.6 · RAC<br/>Primary")]
  subgraph C2["exa06clu02 · GI 23.6"]
    direction LR
    C2N1["exa06vm01clu02<br/>auf exa06dbadm01"]
    C2N2["exa06vm02clu02<br/>auf exa06dbadm02"]
  end
  C2 --> C2D1[("PAYTST<br/>23.6 · RAC<br/>Primary")]
  subgraph H["KVM-Hosts"]
    direction LR
    H1["exa06dbadm01<br/>DB Server"]
    H2["exa06dbadm02<br/>DB Server"]
    H3["exa06dbadm03<br/>DB Server"]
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

### exa06clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa06clu01-scan.corp.example | 10.20.6.57, 10.20.6.58, 10.20.6.59 | 10.20.6.54, 10.20.6.55, 10.20.6.56 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa06vm01clu01](#exa06vm01clu01) | exa06dbadm01 | [DC1-B03](../racks/DC1-B03.md#exa06dbadm01) | 16 | 10.20.6.51 | 64 vCPU | 768 GB |
| [exa06vm02clu01](#exa06vm02clu01) | exa06dbadm02 | [DC1-B03](../racks/DC1-B03.md#exa06dbadm02) | 17 | 10.20.6.52 | 64 vCPU | 768 GB |
| [exa06vm03clu01](#exa06vm03clu01) | exa06dbadm03 | [DC1-B03](../racks/DC1-B03.md#exa06dbadm03) | 18 | 10.20.6.53 | 64 vCPU | 768 GB |

Datenbanken: [PAYPRD](#db-payprd)

### exa06clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa06clu02-scan.corp.example | 10.20.6.67, 10.20.6.68, 10.20.6.69 | 10.20.6.64, 10.20.6.65 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa06vm01clu02](#exa06vm01clu02) | exa06dbadm01 | [DC1-B03](../racks/DC1-B03.md#exa06dbadm01) | 16 | 10.20.6.61 | 16 vCPU | 192 GB |
| [exa06vm02clu02](#exa06vm02clu02) | exa06dbadm02 | [DC1-B03](../racks/DC1-B03.md#exa06dbadm02) | 17 | 10.20.6.62 | 16 vCPU | 192 GB |

Datenbanken: [PAYTST](#db-paytst)

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-payprd"></a>**PAYPRD** | PAYPRD | RAC | 23.6 | Primary | exa06clu01 | PAYPDB | 9,2 TB | 384 GB | PROD | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr | [Datenbankblatt PAYPRD](https://confluence.corp.example/display/DBA/PAYPRD) |
| <a id="db-paytst"></a>**PAYTST** | PAYTST | RAC | 23.6 | Primary | exa06clu02 | PAYPDB | 3,0 TB | 64 GB | TEST | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr |  |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer | Bemerkungen | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa06dbadm01"></a>**exa06dbadm01** | DB Server | X11M Database Server | [DC1-B03](../racks/DC1-B03.md#exa06dbadm01) | 16 | 10.10.6.11 | 10.10.6.21 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1106D01 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/exa06dbadm01) |
| <a id="exa06dbadm02"></a>**exa06dbadm02** | DB Server | X11M Database Server | [DC1-B03](../racks/DC1-B03.md#exa06dbadm02) | 17 | 10.10.6.12 | 10.10.6.22 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1106D02 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/exa06dbadm02) |
| <a id="exa06dbadm03"></a>**exa06dbadm03** | DB Server | X11M Database Server | [DC1-B03](../racks/DC1-B03.md#exa06dbadm03) | 18 | 10.10.6.13 | 10.10.6.23 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1106D03 | KVM-Host | [Serverblatt](https://confluence.corp.example/display/INFRA/exa06dbadm03) |

- **exa06dbadm01**: [exa06vm01clu01](#exa06vm01clu01), [exa06vm01clu02](#exa06vm01clu02)
- **exa06dbadm02**: [exa06vm02clu01](#exa06vm02clu01), [exa06vm02clu02](#exa06vm02clu02)
- **exa06dbadm03**: [exa06vm03clu01](#exa06vm03clu01)

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

## Virtuelle Maschinen (KVM)

| Hostname | Host | Mgmt IP | Client IP | Backup IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="exa06vm01clu01"></a>**exa06vm01clu01** | [exa06dbadm01](#exa06dbadm01) ([DC1-B03](../racks/DC1-B03.md#exa06dbadm01)) | 10.10.6.71 | 10.20.6.51 | 10.30.6.51 | 64 vCPU | 768 GB |
| <a id="exa06vm02clu01"></a>**exa06vm02clu01** | [exa06dbadm02](#exa06dbadm02) ([DC1-B03](../racks/DC1-B03.md#exa06dbadm02)) | 10.10.6.72 | 10.20.6.52 | 10.30.6.52 | 64 vCPU | 768 GB |
| <a id="exa06vm03clu01"></a>**exa06vm03clu01** | [exa06dbadm03](#exa06dbadm03) ([DC1-B03](../racks/DC1-B03.md#exa06dbadm03)) | 10.10.6.73 | 10.20.6.53 | 10.30.6.53 | 64 vCPU | 768 GB |
| <a id="exa06vm01clu02"></a>**exa06vm01clu02** | [exa06dbadm01](#exa06dbadm01) ([DC1-B03](../racks/DC1-B03.md#exa06dbadm01)) | 10.10.6.81 | 10.20.6.61 | 10.30.6.61 | 16 vCPU | 192 GB |
| <a id="exa06vm02clu02"></a>**exa06vm02clu02** | [exa06dbadm02](#exa06dbadm02) ([DC1-B03](../racks/DC1-B03.md#exa06dbadm02)) | 10.10.6.82 | 10.20.6.62 | 10.30.6.62 | 16 vCPU | 192 GB |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa06celadm01"></a>**exa06celadm01** | Storage Cell | X11M EF Storage Server | [DC1-B03](../racks/DC1-B03.md#exa06celadm01) | 2-3 | 10.10.6.101 | 10.10.6.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1106C01 |
| <a id="exa06celadm02"></a>**exa06celadm02** | Storage Cell | X11M EF Storage Server | [DC1-B03](../racks/DC1-B03.md#exa06celadm02) | 4-5 | 10.10.6.102 | 10.10.6.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1106C02 |
| <a id="exa06celadm03"></a>**exa06celadm03** | Storage Cell | X11M EF Storage Server | [DC1-B03](../racks/DC1-B03.md#exa06celadm03) | 6-7 | 10.10.6.103 | 10.10.6.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 8× 30,72 TB Flash | AK1106C03 |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="exa06sw-rocea"></a>**exa06sw-rocea** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-B03](../racks/DC1-B03.md#exa06sw-rocea) | 20 | 10.10.6.51 | FDO26A01 | Leaf A, 100 Gb/s |
| <a id="exa06sw-adm"></a>**exa06sw-adm** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [DC1-B03](../racks/DC1-B03.md#exa06sw-adm) | 21 | 10.10.6.50 | FDO26A03 | Managementnetz |
| <a id="exa06sw-roceb"></a>**exa06sw-roceb** | RoCE Switch | Cisco Nexus 9336C-FX2 | [DC1-B03](../racks/DC1-B03.md#exa06sw-roceb) | 22 | 10.10.6.52 | FDO26A02 | Leaf B, 100 Gb/s |
| <a id="exa06-pdua"></a>**exa06-pdua** | PDU | PDU 22 kW, 3-phasig | [DC1-B03](../racks/DC1-B03.md#exa06-pdua) | 0 | 10.10.6.61 |  | Stromkreis A |
| <a id="exa06-pdub"></a>**exa06-pdub** | PDU | PDU 22 kW, 3-phasig | [DC1-B03](../racks/DC1-B03.md#exa06-pdub) | 0 | 10.10.6.62 |  | Stromkreis B |

[↑ Seitenanfang](#exa06) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B03](../racks/DC1-B03.md)

