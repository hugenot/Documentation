[Rack-Ansicht](../README.md#rack-ansicht) › [fi25](../racks/fi25.md) › **EXA09**

# EXA09

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Full Rack HC (KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Racks | [fi25](../racks/fi25.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi25clu01 · GI 23.6"]
    direction LR
    C1N1["fi25n01v01<br/>auf fi25n01"]
    C1N2["fi25n02v01<br/>auf fi25n02"]
    C1N3["fi25n03v01<br/>auf fi25n03"]
    C1N4["fi25n04v01<br/>auf fi25n04"]
    C1N5["fi25n05v01<br/>auf fi25n05"]
    C1N6["fi25n06v01<br/>auf fi25n06"]
    C1N7["fi25n07v01<br/>auf fi25n07"]
    C1N8["fi25n08v01<br/>auf fi25n08"]
  end
  C1 --> C1D1[("SAPPRD<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D2[("BWPRD<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("MESPRD<br/>23.6 · RAC<br/>Primary")]
  subgraph C2["fi25clu02 · GI 23.6"]
    direction LR
    C2N1["fi25n01v02<br/>auf fi25n01"]
    C2N2["fi25n02v02<br/>auf fi25n02"]
    C2N3["fi25n03v02<br/>auf fi25n03"]
    C2N4["fi25n04v02<br/>auf fi25n04"]
  end
  C2 --> C2D1[("SAPQAS<br/>19.25 · RAC<br/>Primary")]
  C2 --> C2D2[("BWQAS<br/>19.25 · RAC One Node<br/>Primary")]
  subgraph H["KVM-Hosts"]
    direction LR
    H1["fi25n01<br/>DB Server"]
    H2["fi25n02<br/>DB Server"]
    H3["fi25n03<br/>DB Server"]
    H4["fi25n04<br/>DB Server"]
    H5["fi25n05<br/>DB Server"]
    H6["fi25n06<br/>DB Server"]
    H7["fi25n07<br/>DB Server"]
    H8["fi25n08<br/>DB Server"]
  end
  C1N1 -.- H1
  C1N2 -.- H2
  C1N3 -.- H3
  C1N4 -.- H4
  C1N5 -.- H5
  C1N6 -.- H6
  C1N7 -.- H7
  C1N8 -.- H8
  C2N1 -.- H1
  C2N2 -.- H2
  C2N3 -.- H3
  C2N4 -.- H4
  NET{{"RoCE 100 Gb/s"}}
  H --- NET
  S1["14× Storage Cell<br/>ORACLE SERVER E6-2L HC"]
  NET --- S1
```

## Cluster

### fi25clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi25clu01-scan.corp.example | 10.20.9.31, 10.20.9.32, 10.20.9.33 | 10.20.9.41, 10.20.9.42, 10.20.9.43, 10.20.9.44, 10.20.9.45, 10.20.9.46, 10.20.9.47, 10.20.9.48 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi25n01v01](#fi25n01v01) | fi25n01 | [fi25](../racks/fi25.md#fi25n01) | 33 |  |  |  |
| [fi25n02v01](#fi25n02v01) | fi25n02 | [fi25](../racks/fi25.md#fi25n02) | 34 |  |  |  |
| [fi25n03v01](#fi25n03v01) | fi25n03 | [fi25](../racks/fi25.md#fi25n03) | 35 |  |  |  |
| [fi25n04v01](#fi25n04v01) | fi25n04 | [fi25](../racks/fi25.md#fi25n04) | 36 |  |  |  |
| [fi25n05v01](#fi25n05v01) | fi25n05 | [fi25](../racks/fi25.md#fi25n05) | 37 |  |  |  |
| [fi25n06v01](#fi25n06v01) | fi25n06 | [fi25](../racks/fi25.md#fi25n06) | 38 |  |  |  |
| [fi25n07v01](#fi25n07v01) | fi25n07 | [fi25](../racks/fi25.md#fi25n07) | 39 |  |  |  |
| [fi25n08v01](#fi25n08v01) | fi25n08 | [fi25](../racks/fi25.md#fi25n08) | 40 |  |  |  |

Datenbanken: [SAPPRD](#db-sapprd), [BWPRD](#db-bwprd), [MESPRD](#db-mesprd)

### fi25clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi25clu02-scan.corp.example | 10.20.9.71, 10.20.9.72, 10.20.9.73 | 10.20.9.61, 10.20.9.62, 10.20.9.63, 10.20.9.64 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi25n01v02](#fi25n01v02) | fi25n01 | [fi25](../racks/fi25.md#fi25n01) | 33 |  |  |  |
| [fi25n02v02](#fi25n02v02) | fi25n02 | [fi25](../racks/fi25.md#fi25n02) | 34 |  |  |  |
| [fi25n03v02](#fi25n03v02) | fi25n03 | [fi25](../racks/fi25.md#fi25n03) | 35 |  |  |  |
| [fi25n04v02](#fi25n04v02) | fi25n04 | [fi25](../racks/fi25.md#fi25n04) | 36 |  |  |  |

Datenbanken: [SAPQAS](#db-sapqas), [BWQAS](#db-bwqas)

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-sapprd"></a>**SAPPRD** | SAPPRD | RAC | 19.25 | Primary | fi25clu01 | SAPPDB | 58,4 TB | 1536 GB |
| <a id="db-bwprd"></a>**BWPRD** | BWPRD | RAC | 19.25 | Primary | fi25clu01 | BWPDB | 121,0 TB | 1024 GB |
| <a id="db-mesprd"></a>**MESPRD** | MESPRD | RAC | 23.6 | Primary | fi25clu01 | MESPDB1, MESPDB2 | 11,3 TB | 384 GB |
| <a id="db-sapqas"></a>**SAPQAS** | SAPQAS | RAC | 19.25 | Primary | fi25clu02 | SAPPDB | 22,7 TB | 384 GB |
| <a id="db-bwqas"></a>**BWQAS** | BWQAS | RAC One Node | 19.25 | Primary | fi25clu02 | BWPDB | 18,2 TB | 256 GB |

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi25n01"></a>**fi25n01** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n01) | 33 | 10.10.9.11 | 10.10.9.21 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D01 |
| <a id="fi25n02"></a>**fi25n02** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n02) | 34 | 10.10.9.12 | 10.10.9.22 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D02 |
| <a id="fi25n03"></a>**fi25n03** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n03) | 35 | 10.10.9.13 | 10.10.9.23 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D03 |
| <a id="fi25n04"></a>**fi25n04** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n04) | 36 | 10.10.9.14 | 10.10.9.24 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D04 |
| <a id="fi25n05"></a>**fi25n05** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n05) | 37 | 10.10.9.15 | 10.10.9.25 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D05 |
| <a id="fi25n06"></a>**fi25n06** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n06) | 38 | 10.10.9.16 | 10.10.9.26 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D06 |
| <a id="fi25n07"></a>**fi25n07** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n07) | 39 | 10.10.9.17 | 10.10.9.27 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D07 |
| <a id="fi25n08"></a>**fi25n08** | DB Server | ORACLE SERVER E6-2L | [fi25](../racks/fi25.md#fi25n08) | 40 | 10.10.9.18 | 10.10.9.28 | 2× AMD EPYC 9J25, 192 Kerne | 3072 GB | 2× 3,84 TB NVMe | AK1109D08 |

- **fi25n01**: [fi25n01v01](#fi25n01v01), [fi25n01v02](#fi25n01v02)
- **fi25n02**: [fi25n02v01](#fi25n02v01), [fi25n02v02](#fi25n02v02)
- **fi25n03**: [fi25n03v01](#fi25n03v01), [fi25n03v02](#fi25n03v02)
- **fi25n04**: [fi25n04v01](#fi25n04v01), [fi25n04v02](#fi25n04v02)
- **fi25n05**: [fi25n05v01](#fi25n05v01)
- **fi25n06**: [fi25n06v01](#fi25n06v01)
- **fi25n07**: [fi25n07v01](#fi25n07v01)
- **fi25n08**: [fi25n08v01](#fi25n08v01)

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

## Virtuelle Maschinen (KVM)

| Hostname | Host |
| --- | --- |
| <a id="fi25n01v01"></a>**fi25n01v01** | [fi25n01](#fi25n01) ([fi25](../racks/fi25.md#fi25n01)) |
| <a id="fi25n02v01"></a>**fi25n02v01** | [fi25n02](#fi25n02) ([fi25](../racks/fi25.md#fi25n02)) |
| <a id="fi25n03v01"></a>**fi25n03v01** | [fi25n03](#fi25n03) ([fi25](../racks/fi25.md#fi25n03)) |
| <a id="fi25n04v01"></a>**fi25n04v01** | [fi25n04](#fi25n04) ([fi25](../racks/fi25.md#fi25n04)) |
| <a id="fi25n05v01"></a>**fi25n05v01** | [fi25n05](#fi25n05) ([fi25](../racks/fi25.md#fi25n05)) |
| <a id="fi25n06v01"></a>**fi25n06v01** | [fi25n06](#fi25n06) ([fi25](../racks/fi25.md#fi25n06)) |
| <a id="fi25n07v01"></a>**fi25n07v01** | [fi25n07](#fi25n07) ([fi25](../racks/fi25.md#fi25n07)) |
| <a id="fi25n08v01"></a>**fi25n08v01** | [fi25n08](#fi25n08) ([fi25](../racks/fi25.md#fi25n08)) |
| <a id="fi25n01v02"></a>**fi25n01v02** | [fi25n01](#fi25n01) ([fi25](../racks/fi25.md#fi25n01)) |
| <a id="fi25n02v02"></a>**fi25n02v02** | [fi25n02](#fi25n02) ([fi25](../racks/fi25.md#fi25n02)) |
| <a id="fi25n03v02"></a>**fi25n03v02** | [fi25n03](#fi25n03) ([fi25](../racks/fi25.md#fi25n03)) |
| <a id="fi25n04v02"></a>**fi25n04v02** | [fi25n04](#fi25n04) ([fi25](../racks/fi25.md#fi25n04)) |

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi25c01"></a>**fi25c01** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c01) | 2-3 | 10.10.9.101 | 10.10.9.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C01 |
| <a id="fi25c02"></a>**fi25c02** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c02) | 4-5 | 10.10.9.102 | 10.10.9.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C02 |
| <a id="fi25c03"></a>**fi25c03** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c03) | 6-7 | 10.10.9.103 | 10.10.9.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C03 |
| <a id="fi25c04"></a>**fi25c04** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c04) | 8-9 | 10.10.9.104 | 10.10.9.124 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C04 |
| <a id="fi25c05"></a>**fi25c05** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c05) | 10-11 | 10.10.9.105 | 10.10.9.125 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C05 |
| <a id="fi25c06"></a>**fi25c06** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c06) | 12-13 | 10.10.9.106 | 10.10.9.126 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C06 |
| <a id="fi25c07"></a>**fi25c07** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c07) | 14-15 | 10.10.9.107 | 10.10.9.127 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C07 |
| <a id="fi25c08"></a>**fi25c08** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c08) | 16-17 | 10.10.9.108 | 10.10.9.128 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C08 |
| <a id="fi25c09"></a>**fi25c09** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c09) | 18-19 | 10.10.9.109 | 10.10.9.129 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C09 |
| <a id="fi25c10"></a>**fi25c10** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c10) | 23-24 | 10.10.9.110 | 10.10.9.130 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C10 |
| <a id="fi25c11"></a>**fi25c11** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c11) | 25-26 | 10.10.9.111 | 10.10.9.131 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C11 |
| <a id="fi25c12"></a>**fi25c12** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c12) | 27-28 | 10.10.9.112 | 10.10.9.132 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C12 |
| <a id="fi25c13"></a>**fi25c13** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c13) | 29-30 | 10.10.9.113 | 10.10.9.133 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C13 |
| <a id="fi25c14"></a>**fi25c14** | Storage Cell | ORACLE SERVER E6-2L HC | [fi25](../racks/fi25.md#fi25c14) | 31-32 | 10.10.9.114 | 10.10.9.134 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1109C14 |

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP |
| --- | --- | --- | --- | --- | --- |
| <a id="fi25sw-rocea01"></a>**fi25sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi25](../racks/fi25.md#fi25sw-rocea01) | 20 | 10.10.9.51 |
| <a id="fi25sw-adm01"></a>**fi25sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi25](../racks/fi25.md#fi25sw-adm01) | 21 | 10.10.9.50 |
| <a id="fi25sw-roceb01"></a>**fi25sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi25](../racks/fi25.md#fi25sw-roceb01) | 22 | 10.10.9.52 |
| <a id="fi25pdu-a"></a>**fi25pdu-a** | PDU |  | [fi25](../racks/fi25.md#fi25pdu-a) | 0 | 10.10.9.61 |
| <a id="fi25pdu-b"></a>**fi25pdu-b** | PDU |  | [fi25](../racks/fi25.md#fi25pdu-b) | 0 | 10.10.9.62 |

[↑ Seitenanfang](#exa09) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi25](../racks/fi25.md)

