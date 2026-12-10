> Manuell gepflegt (Testdaten, fiktiv). Links als [Text](https://…) eintragen.

| DB Unique Name | Umgebung | Data Guard | Backup | Verantwortlich | Dokumentation |
| --- | --- | --- | --- | --- | --- |
| ERPPRD | PROD |  | RMAN nach ZDLRA, L1 täglich | Team ERP | [Datenbankblatt ERPPRD](https://confluence.corp.example/display/DBA/ERPPRD) |
| ERPTST | TEST |  | RMAN nach ZDLRA, L1 täglich | Team ERP |  |
| ERPDEV | DEV |  | RMAN nach ZDLRA, L1 täglich | Team ERP |  |
| FINPRD_DC1 | PROD | Primary → FINPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| HRPRD_DC1 | PROD | Primary → HRPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |
| CRMPRD_DC1 | PROD | Primary → CRMPRD_DC2 | RMAN nach ZDLRA, L1 täglich | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |
| DWHPRD_DC1 | PROD |  | RMAN auf ZFS, L1 täglich | Team BI | [Datenbankblatt DWHPRD](https://confluence.corp.example/display/DBA/DWHPRD) |
| BILLPRD_DC1 | PROD | Primary → BILLPRD_DC2 | RMAN auf ZFS, L1 täglich | Team Billing | [Datenbankblatt BILLPRD](https://confluence.corp.example/display/DBA/BILLPRD) |
| LOGPRD | PROD |  | RMAN auf ZFS, L1 täglich | Team Plattform | [Datenbankblatt LOGPRD](https://confluence.corp.example/display/DBA/LOGPRD) |
| ANAPRD | PROD |  | RMAN auf ZFS, L1 täglich | Team BI | [Datenbankblatt ANAPRD](https://confluence.corp.example/display/DBA/ANAPRD) |
| FINPRD_DC2 | PROD (DR) | Physical Standby ← FINPRD_DC1 | Keins (Sicherung über Primary) | Team Finanzen | [Datenbankblatt FINPRD](https://confluence.corp.example/display/DBA/FINPRD) |
| HRPRD_DC2 | PROD (DR) | Physical Standby ← HRPRD_DC1 | Keins (Sicherung über Primary) | Team DBA | [Datenbankblatt HRPRD](https://confluence.corp.example/display/DBA/HRPRD) |
| CRMPRD_DC2 | PROD (DR) | Physical Standby ← CRMPRD_DC1 | Keins (Sicherung über Primary) | Team CRM | [Datenbankblatt CRMPRD](https://confluence.corp.example/display/DBA/CRMPRD) |
| BILLPRD_DC2 | PROD (DR) | Physical Standby ← BILLPRD_DC1 | Keins (Sicherung über Primary) | Team Billing | [Datenbankblatt BILLPRD](https://confluence.corp.example/display/DBA/BILLPRD) |
| PAYPRD | PROD |  | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr | [Datenbankblatt PAYPRD](https://confluence.corp.example/display/DBA/PAYPRD) |
| PAYTST | TEST |  | RMAN nach ZDLRA, L1 täglich | Team Zahlungsverkehr |  |
| APPDEV | DEV |  | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| APPTST | TEST |  | RMAN auf ZFS, L1 täglich | Team Anwendungen |  |
| QADB | PROD |  | RMAN auf ZFS, L1 täglich | Team QA | [Datenbankblatt QADB](https://confluence.corp.example/display/DBA/QADB) |
| FACHPRD | PROD |  | RMAN auf NFS, L1 täglich | Team Fachanwendungen |  |
| CRMTST | TEST |  | RMAN auf NFS, wöchentlich | Team CRM |  |
| FINTST | TEST |  | RMAN auf NFS, wöchentlich | Team Finanzen |  |
| DEVCDB | DEV |  | Keins | Team Anwendungen |  |
