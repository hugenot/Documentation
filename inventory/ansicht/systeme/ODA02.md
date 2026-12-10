[Rack-Ansicht](../README.md#rack-ansicht) › [fi24](../racks/fi24.md) › **ODA02**

# ODA02

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Database Appliance X11-L |
| Software | ODA 19.25.0.0.0 |
| Rolle | Kleinere Fachanwendungen |
| Racks | [fi24](../racks/fi24.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi24n01-has · GI 19.25 (Oracle Restart)"]
    direction LR
    C1N1["fi24n01<br/>10.20.34.11"]
  end
  C1 --> C1D1[("FACHPRD<br/>19.25 · Single Instance<br/>Primary")]
```

## Cluster

### fi24n01-has

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
|  |  |  | 19.25 (Oracle Restart) | ODA 19.25 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi24n01](#fi24n01) |  | [fi24](../racks/fi24.md#fi24n01) | 12–13 | 10.20.34.11 | 2× AMD EPYC 9334, 64 Kerne | 768 GB |

Datenbanken: [FACHPRD](#db-fachprd)

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi24](../racks/fi24.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-fachprd"></a>**FACHPRD** | FACHPRD | Single Instance | 19.25 | Primary | fi24n01-has | FACH1, FACH2 | 3,6 TB | 128 GB | PROD | RMAN auf NFS, wöchentlich | Team Fachanwendungen |

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi24](../racks/fi24.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi24n01"></a>**fi24n01** | ODA Node | ODA X11-L Server | [fi24](../racks/fi24.md#fi24n01) | 12-13 | 10.10.34.11 | 10.20.34.11 | 10.30.34.11 | 2× AMD EPYC 9334, 64 Kerne | 768 GB | 8× 7,68 TB NVMe | OD34N01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi24n01) |

[↑ Seitenanfang](#oda02) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi24](../racks/fi24.md)

