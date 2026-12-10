[↑ Zurück zur Rack-Ansicht](../README.md#rack-ansicht)

# EXA01

| Eigenschaft | Wert |
| --- | --- |
| Modell | Oracle Exadata X11M, Quarter Rack HC (KVM) |
| Software | Exadata System Software 25.1.2.0.0.250110 |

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
```

## Cluster

### exa01clu01

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa01clu01-scan.corp.example | 10.20.1.57, 10.20.1.58, 10.20.1.59 | 10.20.1.54, 10.20.1.55 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa01vm01clu01](#exa01vm01clu01) | exa01dbadm01 |  |  | 10.20.1.51 | 48 vCPU | 512 GB |
| [exa01vm02clu01](#exa01vm02clu01) | exa01dbadm02 |  |  | 10.20.1.52 | 48 vCPU | 512 GB |

Datenbanken: [ERPPRD](#db-erpprd)

### exa01clu02

| SCAN | SCAN IP | VIP | Grid Infrastructure | OS / Image |
| --- | --- | --- | --- | --- |
| exa01clu02-scan.corp.example | 10.20.1.67, 10.20.1.68, 10.20.1.69 | 10.20.1.64, 10.20.1.65 | 23.6 | Exadata 25.1.2.0.0.250110 (OL 8.10) |

| Knoten | Host | Rack | HE | Client IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| [exa01vm01clu02](#exa01vm01clu02) | exa01dbadm01 |  |  | 10.20.1.61 | 24 vCPU | 256 GB |
| [exa01vm02clu02](#exa01vm02clu02) | exa01dbadm02 |  |  | 10.20.1.62 | 24 vCPU | 256 GB |

Datenbanken: [ERPTST](#db-erptst), [ERPDEV](#db-erpdev)

[↑ Zurück zur Rack-Ansicht](../README.md#rack-ansicht)

## Datenbanken

| DB Unique Name | DB Name | Typ | Version | Rolle | Cluster | PDB | Größe | SGA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="db-erpprd"></a>**ERPPRD** | ERPPRD | RAC | 19.25 | Primary | exa01clu01 | ERPPDB | 12,6 TB | 256 GB |
| <a id="db-erptst"></a>**ERPTST** | ERPTST | RAC | 19.25 | Primary | exa01clu02 | ERPPDB | 6,1 TB | 96 GB |
| <a id="db-erpdev"></a>**ERPDEV** | ERPDEV | Single Instance | 23.6 | Primary | exa01clu02 | ERPDEV1, ERPDEV2 | 1,4 TB | 48 GB |

[↑ Zurück zur Rack-Ansicht](../README.md#rack-ansicht)

## Virtuelle Maschinen (KVM)

| Hostname | Host | Mgmt IP | Client IP | Backup IP | CPU | RAM |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="exa01vm01clu01"></a>**exa01vm01clu01** | exa01dbadm01 | 10.10.1.71 | 10.20.1.51 | 10.30.1.51 | 48 vCPU | 512 GB |
| <a id="exa01vm02clu01"></a>**exa01vm02clu01** | exa01dbadm02 | 10.10.1.72 | 10.20.1.52 | 10.30.1.52 | 48 vCPU | 512 GB |
| <a id="exa01vm01clu02"></a>**exa01vm01clu02** | exa01dbadm01 | 10.10.1.81 | 10.20.1.61 | 10.30.1.61 | 24 vCPU | 256 GB |
| <a id="exa01vm02clu02"></a>**exa01vm02clu02** | exa01dbadm02 | 10.10.1.82 | 10.20.1.62 | 10.30.1.62 | 24 vCPU | 256 GB |

[↑ Zurück zur Rack-Ansicht](../README.md#rack-ansicht)

