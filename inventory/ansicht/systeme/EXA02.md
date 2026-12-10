[Rack-Ansicht](../README.md#rack-ansicht) › [fi12](../racks/fi12.md) › **EXA02**

# EXA02

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Half Rack HC |
| Software | Exadata System Software 25.1.2.0.0.250110 |
| Racks | [fi12](../racks/fi12.md) |

## Topologie

```mermaid
flowchart TB
  subgraph H["Weitere Server"]
    direction LR
    H1["fi12n01<br/>DB Server"]
    H2["fi12n02<br/>DB Server"]
    H3["fi12n03<br/>DB Server"]
    H4["fi12n04<br/>DB Server"]
  end
  NET{{"RoCE 100 Gb/s"}}
  H --- NET
  S1["7× Storage Cell<br/>X11M HC Storage Server"]
  NET --- S1
```

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi12n01"></a>**fi12n01** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n01) | 16 | 10.10.2.11 | 10.10.2.21 | 10.20.2.11 | 10.30.2.11 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D01 |
| <a id="fi12n02"></a>**fi12n02** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n02) | 17 | 10.10.2.12 | 10.10.2.22 | 10.20.2.12 | 10.30.2.12 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D02 |
| <a id="fi12n03"></a>**fi12n03** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n03) | 18 | 10.10.2.13 | 10.10.2.23 | 10.20.2.13 | 10.30.2.13 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D03 |
| <a id="fi12n04"></a>**fi12n04** | DB Server | X11M Database Server | [fi12](../racks/fi12.md#fi12n04) | 19 | 10.10.2.14 | 10.10.2.24 | 10.20.2.14 | 10.30.2.14 | 2× AMD EPYC 9J25, 192 Kerne | 1536 GB | 2× 3,84 TB NVMe | AK1102D04 |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Mgmt IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi12c01"></a>**fi12c01** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c01) | 2-3 | 10.10.2.101 | 10.10.2.121 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C01 |
| <a id="fi12c02"></a>**fi12c02** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c02) | 4-5 | 10.10.2.102 | 10.10.2.122 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C02 |
| <a id="fi12c03"></a>**fi12c03** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c03) | 6-7 | 10.10.2.103 | 10.10.2.123 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C03 |
| <a id="fi12c04"></a>**fi12c04** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c04) | 8-9 | 10.10.2.104 | 10.10.2.124 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C04 |
| <a id="fi12c05"></a>**fi12c05** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c05) | 10-11 | 10.10.2.105 | 10.10.2.125 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C05 |
| <a id="fi12c06"></a>**fi12c06** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c06) | 12-13 | 10.10.2.106 | 10.10.2.126 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C06 |
| <a id="fi12c07"></a>**fi12c07** | Storage Cell | X11M HC Storage Server | [fi12](../racks/fi12.md#fi12c07) | 14-15 | 10.10.2.107 | 10.10.2.127 | 2× AMD EPYC 9J15, 64 Kerne | 1536 GB | 12× 22 TB HDD, 4× 6,8 TB Flash | AK1102C07 |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

## Netzwerk und Stromversorgung

| Hostname | Typ | Modell | Rack | HE | Mgmt IP |
| --- | --- | --- | --- | --- | --- |
| <a id="fi12sw-rocea01"></a>**fi12sw-rocea01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi12](../racks/fi12.md#fi12sw-rocea01) | 20 | 10.10.2.51 |
| <a id="fi12sw-adm01"></a>**fi12sw-adm01** | Mgmt Switch | Cisco Nexus 9348GC-FX3 | [fi12](../racks/fi12.md#fi12sw-adm01) | 21 | 10.10.2.50 |
| <a id="fi12sw-roceb01"></a>**fi12sw-roceb01** | RoCE Switch | Cisco Nexus 9336C-FX2 | [fi12](../racks/fi12.md#fi12sw-roceb01) | 22 | 10.10.2.52 |
| <a id="fi12pdu-a"></a>**fi12pdu-a** | PDU | PDU 22 kW, 3-phasig | [fi12](../racks/fi12.md#fi12pdu-a) | 0 | 10.10.2.61 |
| <a id="fi12pdu-b"></a>**fi12pdu-b** | PDU | PDU 22 kW, 3-phasig | [fi12](../racks/fi12.md#fi12pdu-b) | 0 | 10.10.2.62 |

[↑ Seitenanfang](#exa02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi12](../racks/fi12.md)

