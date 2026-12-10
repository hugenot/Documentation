[Rack-Ansicht](../README.md#rack-ansicht) › [DC2-B06](../racks/DC2-B06.md) › **ODA02**

# ODA02

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Database Appliance X11-L |
| Software | ODA 19.25.0.0.0 |
| Rolle | Kleinere Fachanwendungen |
| Racks | [DC2-B06](../racks/DC2-B06.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["oda02-has · GI 19.25 (Oracle Restart)"]
    direction LR
    C1N1["oda02<br/>10.21.2.11"]
  end
  C1 --> C1D1[("FACHPRD<br/>19.25 · Single Instance<br/>Primary")]
```

## Cluster

### oda02-has

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
|  |  |  | 19.25 (Oracle Restart) | ODA 19.25 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [oda02](#oda02) |  | [DC2-B06](../racks/DC2-B06.md#oda02) | 20–21 | 10.21.2.11 | 2× AMD EPYC 9334, 64 Kerne | 768 GB |

Datenbanken: [FACHPRD](#db-fachprd)

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B06](../racks/DC2-B06.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-fachprd"></a>**FACHPRD** | FACHPRD | Single Instance | 19.25 | Primary | oda02-has | FACH1, FACH2 | 3,6 TB | 128 GB | PROD | RMAN auf NFS, L1 täglich | Team Fachanwendungen |

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B06](../racks/DC2-B06.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="oda02"></a>**oda02** | ODA Node | ODA X11-L | [DC2-B06](../racks/DC2-B06.md#oda02) | 20-21 | 10.11.2.11 | 10.21.2.11 | 10.31.2.11 | 2× AMD EPYC 9334, 64 Kerne | 768 GB | 8× 7,68 TB NVMe | OD11L00001 |

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC2-B06](../racks/DC2-B06.md)

