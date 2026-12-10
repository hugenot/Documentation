[Rack-Ansicht](../README.md#rack-ansicht) › [fi16](../racks/fi16.md) › **ODA01**

# ODA01

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Database Appliance X11-HA |
| Software | ODA 19.25.0.0.0 |
| Rolle | Test- und Entwicklungsdatenbanken |
| Racks | [fi16](../racks/fi16.md) |

## Topologie

```mermaid
flowchart TB
  subgraph C1["fi16clu01 · GI 19.25"]
    direction LR
    C1N1["fi16n01<br/>10.20.36.11"]
    C1N2["fi16n02<br/>10.20.36.12"]
  end
  C1 --> C1D1[("CRMTST<br/>19.25 · RAC One Node<br/>Primary")]
  C1 --> C1D2[("FINTST<br/>19.25 · RAC<br/>Primary")]
  C1 --> C1D3[("DEVCDB<br/>19.25 · Single Instance<br/>Primary")]
  S1["1× Disk Shelf<br/>ODA X11-HA Storage Shelf"]
```

## Cluster

### fi16clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| fi16clu01-scan.corp.example | 10.20.36.31, 10.20.36.32 | 10.20.36.21, 10.20.36.22 | 19.25 | ODA 19.25 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [fi16n01](#fi16n01) |  | [fi16](../racks/fi16.md#fi16n01) | 12–13 | 10.20.36.11 | 2× AMD EPYC 9334, 64 Kerne | 512 GB |
| [fi16n02](#fi16n02) |  | [fi16](../racks/fi16.md#fi16n02) | 14–15 | 10.20.36.12 | 2× AMD EPYC 9334, 64 Kerne | 512 GB |

Datenbanken: [CRMTST](#db-crmtst), [FINTST](#db-fintst), [DEVCDB](#db-devcdb)

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi16](../racks/fi16.md)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA | Umgebung | Backup | Verantwortlich |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-crmtst"></a>**CRMTST** | CRMTST | RAC One Node | 19.25 | Primary | fi16clu01 | CRMPDB | 3,2 TB | 64 GB | TEST | RMAN auf NFS, wöchentlich | Team CRM |
| <a id="db-fintst"></a>**FINTST** | FINTST | RAC | 19.25 | Primary | fi16clu01 | FINPDB1 | 4,5 TB | 64 GB | TEST | RMAN auf NFS, wöchentlich | Team Finanzen |
| <a id="db-devcdb"></a>**DEVCDB** | DEVCDB | Single Instance | 19.25 | Primary | fi16clu01 | APPDEV1, APPDEV2, APPDEV3 | 0,8 TB | 32 GB | DEV | RMAN auf NFS, wöchentlich | Team Anwendungen |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi16](../racks/fi16.md)

## Server

| Hostname | Typ | Modell | Rack | HE | ILOM IP | Client IP | Backup IP | CPU | RAM | Festplatten | Seriennummer | Dokumentation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="fi16n01"></a>**fi16n01** | ODA Node | ODA X11-HA Server | [fi16](../racks/fi16.md#fi16n01) | 12-13 | 10.10.36.11 | 10.20.36.11 | 10.30.36.11 | 2× AMD EPYC 9334, 64 Kerne | 512 GB | 2× 480 GB SATA | OD36N01 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi16n01) |
| <a id="fi16n02"></a>**fi16n02** | ODA Node | ODA X11-HA Server | [fi16](../racks/fi16.md#fi16n02) | 14-15 | 10.10.36.12 | 10.20.36.12 | 10.30.36.12 | 2× AMD EPYC 9334, 64 Kerne | 512 GB | 2× 480 GB SATA | OD36N02 | [Serverblatt](https://confluence.corp.example/display/INFRA/fi16n02) |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi16](../racks/fi16.md)

## Storage

| Hostname | Typ | Modell | Rack | HE | Seriennummer | Bemerkungen |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="fi16shelf01"></a>**fi16shelf01** | Disk Shelf | ODA X11-HA Storage Shelf | [fi16](../racks/fi16.md#fi16shelf01) | 10-11 | OD11SH0001 | SAS-Anbindung an beide Knoten |

[↑ Seitenanfang](#oda01) · [Rack-Ansicht](../README.md#rack-ansicht) · Rack [fi16](../racks/fi16.md)

