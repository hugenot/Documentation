[Rack-Ansicht](../README.md#rack-ansicht) › [DC1-B05](../racks/DC1-B05.md) › **ODA01**

# ODA01

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Database Appliance X11-HA |
| Software | ODA 19.25.0.0.0 |
| Rolle | Test- und Entwicklungsdatenbanken |
| Racks | [DC1-B05](../racks/DC1-B05.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["oda01-clu · GI 19.25"]
    direction LR
    C1N1["oda01n0<br/>10.20.2.11"]
    C1N2["oda01n1<br/>10.20.2.12"]
  end
  C1 --> C1D1[("CRMTST<br/>19.25 · RAC One Node<br/>Primary")]
  C1 --> C1D2[("FINTST<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("DEVCDB<br/>19.25 · Single Instance<br/>Primary")]
  S1["1× Storage Shelf<br/>ODA X11-HA Storage Shelf"]
  C1 -- SAS --- S1
```

## Cluster

### oda01-clu

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| oda01-scan.corp.example | 10.20.2.31, 10.20.2.32 | 10.20.2.21, 10.20.2.22 | 19.25 | ODA 19.25 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [oda01n0](#oda01n0) |  | [DC1-B05](../racks/DC1-B05.md#oda01n0) | 12–13 | 10.20.2.11 | 2× AMD EPYC 9334, 64 Kerne | 512 GB |
| [oda01n1](#oda01n1) |  | [DC1-B05](../racks/DC1-B05.md#oda01n1) | 14–15 | 10.20.2.12 | 2× AMD EPYC 9334, 64 Kerne | 512 GB |

Datenbanken: [CRMTST](#db-crmtst), [FINTST](#db-fintst), [DEVCDB](#db-devcdb)

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B05](../racks/DC1-B05.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-crmtst"></a>**CRMTST** | CRMTST | RAC One Node | 19.25 | Primary | oda01-clu | CRMPDB | 3,2 TB | 64 GB | TEST | RMAN auf NFS, wöchentlich | Team CRM |
| <a id="db-fintst"></a>**FINTST** | FINTST | RAC | 19.25 | Primary | oda01-clu | FINPDB1 | 4,5 TB | 64 GB | TEST | RMAN auf NFS, wöchentlich | Team Finanzen |
| <a id="db-devcdb"></a>**DEVCDB** | DEVCDB | Single Instance | 19.25 | Primary | oda01-clu | APPDEV1, APPDEV2, APPDEV3 | 0,8 TB | 32 GB | DEV | Keins | Team Anwendungen |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B05](../racks/DC1-B05.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="oda01n0"></a>**oda01n0** | ODA Node | ODA X11-HA Server | [DC1-B05](../racks/DC1-B05.md#oda01n0) | 12-13 | 10.10.2.11 | 10.20.2.11 | 10.30.2.11 | 2× AMD EPYC 9334, 64 Kerne | 512 GB | 2× 480 GB SATA | OD11HA0001 |
| <a id="oda01n1"></a>**oda01n1** | ODA Node | ODA X11-HA Server | [DC1-B05](../racks/DC1-B05.md#oda01n1) | 14-15 | 10.10.2.12 | 10.20.2.12 | 10.30.2.12 | 2× AMD EPYC 9334, 64 Kerne | 512 GB | 2× 480 GB SATA | OD11HA0002 |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B05](../racks/DC1-B05.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="oda01-shelf"></a>**oda01-shelf** | Storage Shelf | ODA X11-HA Storage Shelf | [DC1-B05](../racks/DC1-B05.md#oda01-shelf) | 10-11 | OD11SH0001 | SAS-Anbindung an beide Knoten |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [DC1-B05](../racks/DC1-B05.md)

