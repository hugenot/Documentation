[Rack-Ansicht](../README.md#rack-ansicht) › [fi17](../racks/fi17.md) › **EXA08**

# EXA08

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Half Rack HC |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Racks | [fi17](../racks/fi17.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi17clu01 · GI 23.6"]
    direction LR
    C1N1["fi17n01<br/>10.20.8.11"]
    C1N2["fi17n02<br/>10.20.8.12"]
    C1N3["fi17n03<br/>10.20.8.13"]
    C1N4["fi17n04<br/>10.20.8.14"]
  end
  C1 --> C1D1[("LAGPRD<br/>23.6 · RAC<br/>Primary")]
  C1 --> C1D2[("SCMPRD<br/>23.6 · RAC<br/>Primary")]
  C1 --> C1D3[("LAGTST<br/>23.6 · RAC One Node<br/>Primary")]
  NET{{"RoCE 100 Gb/s"}}
  C1 --- NET
  S1["7× Storage Cell<br/>ORACLE SERVER E6-2L HC"]
  NET --- S1
```

## Cluster

### fi17clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi17clu01-scan.corp.example | 10.20.8.31, 10.20.8.32, 10.20.8.33 | 10.20.8.21, 10.20.8.22, 10.20.8.23, 10.20.8.24 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi17n01](#fi17n01) |  | [fi17](../racks/fi17.md#fi17n01) | 16 | 10.20.8.11 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB |
| [fi17n02](#fi17n02) |  | [fi17](../racks/fi17.md#fi17n02) | 17 | 10.20.8.12 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB |
| [fi17n03](#fi17n03) |  | [fi17](../racks/fi17.md#fi17n03) | 18 | 10.20.8.13 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB |
| [fi17n04](#fi17n04) |  | [fi17](../racks/fi17.md#fi17n04) | 19 | 10.20.8.14 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB |

Datenbanken: [LAGPRD](#db-lagprd), [SCMPRD](#db-scmprd), [LAGTST](#db-lagtst)

[↑ Seitenanfang](#exa08) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi17](../racks/fi17.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-lagprd"></a>**LAGPRD** | LAGPRD | RAC | 23.6 | Primary | fi17clu01 | LAGPDB | 14,8 TB | 512 GB |
| <a id="db-scmprd"></a>**SCMPRD** | SCMPRD | RAC | 23.6 | Primary | fi17clu01 | SCMPDB1, SCMPDB2 | 9,6 TB | 384 GB |
| <a id="db-lagtst"></a>**LAGTST** | LAGTST | RAC One Node | 23.6 | Primary | fi17clu01 | LAGPDB | 3,1 TB | 96 GB |

[↑ Seitenanfang](#exa08) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi17](../racks/fi17.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi17n01"></a>**fi17n01** | DB Server | ORACLE SERVER E6-2L | [fi17](../racks/fi17.md#fi17n01) | 16 | 10.10.8.11 | 10.10.8.21 | 10.20.8.11 | 10.30.8.11 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB | 2× 3,84 TB NVMe | AK1108D01 |
| <a id="fi17n02"></a>**fi17n02** | DB Server | ORACLE SERVER E6-2L | [fi17](../racks/fi17.md#fi17n02) | 17 | 10.10.8.12 | 10.10.8.22 | 10.20.8.12 | 10.30.8.12 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB | 2× 3,84 TB NVMe | AK1108D02 |
| <a id="fi17n03"></a>**fi17n03** | DB Server | ORACLE SERVER E6-2L | [fi17](../racks/fi17.md#fi17n03) | 18 | 10.10.8.13 | 10.10.8.23 | 10.20.8.13 | 10.30.8.13 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB | 2× 3,84 TB NVMe | AK1108D03 |
| <a id="fi17n04"></a>**fi17n04** | DB Server | ORACLE SERVER E6-2L | [fi17](../racks/fi17.md#fi17n04) | 19 | 10.10.8.14 | 10.10.8.24 | 10.20.8.14 | 10.30.8.14 | 2× AMD EPYC 9J25, 192 Kerne | 2304 GB | 2× 3,84 TB NVMe | AK1108D04 |

[↑ Seitenanfang](#exa08) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi17](../racks/fi17.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi17c01"></a>**fi17c01** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c01) | 2-3 | 10.10.8.101 | 10.10.8.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C01 |
| <a id="fi17c02"></a>**fi17c02** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c02) | 4-5 | 10.10.8.102 | 10.10.8.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C02 |
| <a id="fi17c03"></a>**fi17c03** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c03) | 6-7 | 10.10.8.103 | 10.10.8.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C03 |
| <a id="fi17c04"></a>**fi17c04** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c04) | 8-9 | 10.10.8.104 | 10.10.8.124 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C04 |
| <a id="fi17c05"></a>**fi17c05** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c05) | 10-11 | 10.10.8.105 | 10.10.8.125 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C05 |
| <a id="fi17c06"></a>**fi17c06** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c06) | 12-13 | 10.10.8.106 | 10.10.8.126 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C06 |
| <a id="fi17c07"></a>**fi17c07** | Storage Cell | ORACLE SERVER E6-2L HC | [fi17](../racks/fi17.md#fi17c07) | 14-15 | 10.10.8.107 | 10.10.8.127 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1108C07 |

[↑ Seitenanfang](#exa08) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi17](../racks/fi17.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP |
| --- | --- | --- | --- | --- | --- |
| <a id="fi17sw-rocea01"></a>**fi17sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi17](../racks/fi17.md#fi17sw-rocea01) | 20 | 10.10.8.51 |
| <a id="fi17sw-adm01"></a>**fi17sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi17](../racks/fi17.md#fi17sw-adm01) | 21 | 10.10.8.50 |
| <a id="fi17sw-roceb01"></a>**fi17sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi17](../racks/fi17.md#fi17sw-roceb01) | 22 | 10.10.8.52 |
| <a id="fi17pdu-a"></a>**fi17pdu-a** | PDU |  | [fi17](../racks/fi17.md#fi17pdu-a) | 0 | 10.10.8.61 |
| <a id="fi17pdu-b"></a>**fi17pdu-b** | PDU |  | [fi17](../racks/fi17.md#fi17pdu-b) | 0 | 10.10.8.62 |

[↑ Seitenanfang](#exa08) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi17](../racks/fi17.md)

