The next document will define the **Doku V1 Data Import, Export & Migration Centre UI**. This is an important cross-cutting capability: businesses must be able to bring their existing records into Doku, move data between supported systems, export their information and migrate installations without losing control of their business data.

It will build on the existing Data Import, Export & Migration engineering specification and connect with Inventory, POS, Finance, Customers, Procurement, Printing and Organisation Management.

**Filename:** `DOKU_V1_DATA_IMPORT_EXPORT_AND_MIGRATION_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Data Import, Export & Migration Centre UI Specification

**Document ID:** DOKU-UI-DIM-001  
**Product:** Doku  
**Company:** DokuAI  
**Version:** 1.0  
**Status:** Design Specification  
**Target Release:** Doku V1  
**Primary Platform:** Windows Desktop  
**UI Framework:** KivyMD  
**Backend:** Django + Django REST Framework  
**Architecture:** Local-first, API-driven, modular application architecture

---

# 1. Document Purpose

This document defines the user interface, workflows, functional requirements and implementation boundaries for the Doku V1 Data Import, Export & Migration Centre.

The Data Import, Export & Migration Centre provides a controlled environment for moving business information into, out of and between Doku installations.

It enables authorised users to:

- Import existing business records.
- Import products and inventory information.
- Import customer and supplier records.
- Import opening financial balances and supported financial records.
- Import historical sales and purchasing information where supported.
- Import printing customer records and job information where supported.
- Export business records.
- Export reports and documents.
- Create structured business data archives.
- Migrate information from existing software.
- Transfer data between supported Doku installations.
- Review import and export activity.
- Validate data before committing changes.
- Identify duplicate, incomplete or inconsistent records.
- Recover from supported failed operations.

The centre must make data movement understandable to ordinary business users while providing sufficient controls for advanced administrators.

It must not become an unrestricted database editing environment.

The guiding principle is:

**Businesses must be able to bring their information into Doku, manage it responsibly and take it out again without being unnecessarily locked into the platform.**

---

# 2. Product Objectives

## 2.1 Simplify business onboarding

Businesses may already maintain records using:

- Exercise books.
- Paper documents.
- Microsoft Excel.
- CSV spreadsheets.
- Other business software.
- Point-of-sale systems.
- Accounting applications.
- Supplier records.
- Customer databases.

Doku should provide practical ways to move supported information into its environment.

## 2.2 Protect data quality

Imported information must be validated before it becomes part of the live business environment.

Doku should identify:

- Missing required fields.
- Invalid values.
- Duplicate records.
- Inconsistent formats.
- Unsupported data.
- Conflicting records.
- Incorrect relationships.
- Potential financial inconsistencies.

## 2.3 Preserve business ownership

Businesses must retain access to their own information.

Doku should support structured exports and reasonable portability without imposing unnecessary restrictions.

## 2.4 Support different migration sizes

The system should support:

- Small spreadsheet imports.
- Individual record imports.
- Medium-sized business migrations.
- Large data migrations where infrastructure permits.
- Future multi-branch and enterprise migrations.

## 2.5 Make migration understandable

Users should be able to see:

- What information will be imported.
- Where it will go.
- How fields will be mapped.
- Which records have problems.
- What changes will occur.
- Whether the operation completed successfully.

## 2.6 Provide accountable data operations

Every significant import, export or migration operation should be traceable.

Doku must identify who initiated the operation, what was processed, which records were affected and whether the operation succeeded.

---

# 3. Foundational Design Principles

## 3.1 Preview before committing

Users should be able to inspect imported information before it becomes live business data.

## 3.2 Non-destructive by default

Importing data should not silently overwrite existing business records.

Exporting data should not alter the source records.

Migration operations should preserve the original information until the migration has been verified and accepted.

## 3.3 Explicit conflict handling

When imported records conflict with existing records, Doku must explain the conflict and provide supported resolution options.

## 3.4 Domain-aware data handling

Different types of business information require different validation and migration rules.

For example:

- Product records require product-specific validation.
- Financial records require accounting integrity checks.
- Customer records require identity and duplicate checks.
- Inventory records require stock and location validation.
- Printing jobs require workflow and file-reference validation.

A generic spreadsheet import must not bypass these domain-specific rules.

## 3.5 Scope-aware operations

Data operations must identify the relevant:

- Installation.
- Organisation.
- Branch.
- Department.
- Business module.
- Data category.

## 3.6 Permission-controlled execution

The ability to view records does not automatically grant permission to export, import, overwrite, delete or migrate them.

## 3.7 Transparency and portability

Doku must not deliberately make ordinary business data inaccessible through proprietary export restrictions.

Where proprietary application structures are necessary, Doku should provide documented export formats for supported data categories.

---

# 4. Relationship With Existing Doku Environments

The Data Import, Export & Migration Centre integrates with existing Doku environments.

| Environment | Relationship |
|---|---|
| Onboarding & Business Profile Configuration | Initial business data import |
| Business Profile & Organisation Management | Organisation and branch migration |
| POS Terminal | Product, customer and historical sales information |
| Inventory Centre | Product and stock imports |
| Finance Centre | Opening balances and supported financial records |
| Customer Centre | Customer data import and export |
| Procurement Centre | Supplier and purchasing information |
| Printing Centre | Customer records and supported printing job information |
| Administration & Workforce Centre | Employee and workforce information |
| Business Intelligence Centre | Report and analytical data exports |
| Application Settings | System-level data operation configuration |
| Backup & Recovery | Complete installation recovery and backup |
| Security Centre | Permissions, access monitoring and audit |
| Help & Support Centre | Import and migration guidance |
| External Integrations | Provider-based data exchange |

The centre provides a unified interface while individual business services remain responsible for validating and storing their own records.

---

# 5. Main Centre Overview

## 5.1 Main screen

The main screen provides an overview of data operations and direct access to import, export and migration workflows.

```text
┌──────────────────────────────────────────────────────────────┐
│ DOKU DATA IMPORT, EXPORT & MIGRATION                         │
│                                                              │
│ Move, manage and protect your business information.          │
│                                                              │
│ [Search data operations.................................]   │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ DATA OPERATIONS                                              │
│                                                              │
│ [Import Data]       [Export Data]       [Migrate Data]        │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ DATA OVERVIEW                                                │
│                                                              │
│ Imported Records       Exported Records     Pending Jobs     │
│       1,250                 420                  2            │
│                                                              │
│ Failed Operations       Recent Activity                      │
│       1                  4 recent operations                  │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ QUICK IMPORT                                                 │
│                                                              │
│ • Products and inventory                                     │
│ • Customers                                                  │
│ • Suppliers                                                  │
│ • Opening balances                                           │
│ • Supported spreadsheet records                              │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ RECENT OPERATIONS                                            │
│                                                              │
│ Product import       Completed                               │
│ Customer export     Completed                               │
│ Supplier import     Needs review                             │
│                                                              │
└──────────────────────────────────────────────────────────────┘
````

Illustrative counts and statuses must be replaced by actual backend information.

## **5.2 Main screen regions**

1. Centre header.
2. Global operation search.
3. Import action.
4. Export action.
5. Migration action.
6. Data operation overview.
7. Quick import shortcuts.
8. Recent operations.
9. Failed and pending operation alerts.
10. Data portability information.

## **5.3 Primary actions**

### **Import Data**

Opens the guided import workflow.

### **Export Data**

Opens the guided export workflow.

### **Migrate Data**

Opens the migration environment for supported migration scenarios.

These actions should remain visually distinct because they have different purposes and risk profiles.

# **6. Import Centre**

The Import Centre provides a guided process for bringing existing business records into Doku.

## **6.1 Supported import categories**

Potential categories include:

| Category     | Examples                                          |
| ------------ | ------------------------------------------------- |
| Products     | Product catalogue, SKUs, barcodes                 |
| Inventory    | Opening stock, stock locations                    |
| Customers    | Customer profiles and contacts                    |
| Suppliers    | Supplier profiles and contacts                    |
| Finance      | Opening balances and supported historical records |
| Sales        | Supported historical sales records                |
| Procurement  | Purchase orders and supplier records              |
| Workforce    | Employee information, subject to permissions      |
| Printing     | Customer information and supported job records    |
| Organisation | Branches, departments and structures              |
| Documents    | Supported business documents and attachments      |

Actual import availability depends on the relevant V1 module and approved data contract.

## **6.2 Import workflow**

The standard import process should follow these stages:

```
SELECT IMPORT CATEGORY
        │
        ▼
SELECT SOURCE FILE
        │
        ▼
IDENTIFY FILE FORMAT
        │
        ▼
INSPECT SOURCE DATA
        │
        ▼
MAP SOURCE FIELDS
        │
        ▼
VALIDATE RECORDS
        │
        ▼
REVIEW WARNINGS & ERRORS
        │
        ▼
PREVIEW IMPORT
        │
        ▼
AUTHORISE IMPORT
        │
        ▼
PROCESS IMPORT
        │
        ▼
VERIFY RESULTS
        │
        ▼
GENERATE IMPORT REPORT
```

## **6.3 Import wizard**

The interface should use a step-based workflow.

Recommended steps:

1. Select data category.
2. Select source file.
3. Inspect data.
4. Map fields.
5. Configure import rules.
6. Validate records.
7. Review preview.
8. Confirm import.
9. Monitor progress.
10. Review results.

Users should be able to return to earlier steps before committing the import.

## **6.4 Import source selection**

Users should be able to select supported files from:

- Local computer.
- Approved external storage.
- Approved network storage.
- Existing Doku export archives.
- Approved connected providers.

The interface must not treat every file type as safe simply because the user selected it.

File inspection and security validation must follow System Guardian requirements.

# **7. Supported Import File Formats**

V1 should prioritise practical, commonly available formats.

## **7.1 Recommended V1 formats**

| Format              | Use                                                                             |
| ------------------- | ------------------------------------------------------------------------------- |
| CSV                 | Structured tabular data                                                         |
| XLSX                | Spreadsheet data                                                                |
| JSON                | Structured data exchange where supported                                        |
| Doku Export Archive | Supported Doku-to-Doku transfer                                                 |
| PDF                 | Document storage and selected extraction workflows, not general database import |
| TXT                 | Limited structured or reference data where supported                            |

## **7.2 CSV import**

CSV should be a priority because it is widely supported by spreadsheet applications and business systems.

The interface should handle:

- Delimiters.
- Header rows.
- Character encoding.
- Quoted values.
- Date formats.
- Decimal formats.
- Empty fields.
- Duplicate rows.

## **7.3 Excel import**

For XLSX files, users should be able to:

- Select a worksheet.
- Identify the header row.
- Preview records.
- Ignore unused columns.
- Map source columns to Doku fields.

The system should not execute spreadsheet macros.

## **7.4 JSON import**

JSON imports should follow documented Doku data contracts.

Unsupported or malformed structures must be rejected with clear explanations.

## **7.5 PDF and scanned documents**

PDFs may contain structured or unstructured information.

They should not be treated as ordinary database import files.

Where supported, Doku may use OCR and document extraction to identify information, but the extracted results must be reviewed before creating business records.

## **7.6 Format detection**

Doku may automatically suggest a file format, but the user must be able to review the detected format.

Incorrect format detection must not silently alter source data.

# **8. Import Field Mapping**

Field mapping connects source information to Doku's data model.

This is one of the most important import capabilities.

## **8.1 Mapping interface**

Example:

```
SOURCE DATA                 DOKU FIELD
────────────────────────────────────────────
Product Name          →     Product Name
SKU                   →     SKU
Selling Price         →     Selling Price
Quantity              →     Opening Quantity
Barcode               →     Barcode
Category              →     Product Category
```

## **8.2 Mapping actions**

Users should be able to:

- Select a Doku destination field.
- Map source columns.
- Ignore unused source columns.
- Change mappings.
- Apply supported transformations.
- Save reusable mapping templates.
- Preview mapped results.

## **8.3 Automatic field matching**

Doku may suggest mappings based on:

- Column names.
- Known field aliases.
- Data types.
- Sample values.
- Previously approved mapping templates.

Suggested mappings must be visually distinguished from confirmed mappings.

## **8.4 Required fields**

The interface should identify required fields for each import category.

For example, a product import may require:

- Product name.
- A supported product identifier or SKU, depending on the product configuration.
- Product classification where required.
- Valid pricing information where the import is intended to create saleable products.

Required fields must be defined by the relevant domain service rather than hardcoded independently in the UI.

## **8.5 Data transformation**

Potential supported transformations:

- Trim whitespace.
- Standardise date formats.
- Convert decimal separators.
- Normalise telephone numbers.
- Map category names.
- Convert supported measurement units.
- Standardise status values.

Transformations must be previewable.

The original source file should remain unchanged.

## **8.6 Mapping templates**

Users may save mapping templates for recurring imports.

Example:

```
Template: Existing Spreadsheet Products

Source Column       Doku Field
--------------------------------
Item                Product Name
Code                SKU
Retail              Selling Price
Stock               Opening Quantity
Group               Category
```

Templates should be associated with:

- Data category.
- Source format.
- Mapping version.
- Creation identity.
- Applicable organisation where appropriate.

A saved template must not automatically be trusted for a different source structure without validation.

# **9. Import Validation & Data Quality**

Doku must validate imported records before committing them.

## **9.1 Validation categories**

| Category            | Examples                                  |
| ------------------- | ----------------------------------------- |
| Required Fields     | Missing product name                      |
| Data Types          | Text supplied where a number is required  |
| Format              | Invalid date or telephone number          |
| Duplicate Detection | Existing customer or product              |
| Business Rules      | Invalid selling price                     |
| Relationships       | Unknown product category                  |
| Financial Integrity | Unbalanced journal entry                  |
| Permissions         | User cannot import workforce records      |
| Scope               | Record assigned to an unauthorised branch |
| Compatibility       | Unsupported source structure              |

## **9.2 Validation results**

Each record should receive a validation status.

| Status       | Meaning                                |
| ------------ | -------------------------------------- |
| Valid        | Ready for import                       |
| Warning      | Importable with a known concern        |
| Invalid      | Cannot be imported in its current form |
| Duplicate    | Potentially matches an existing record |
| Needs Review | Requires a user decision               |
| Skipped      | Excluded from this operation           |

## **9.3 Validation summary**

Example:

```
IMPORT VALIDATION

Total Records: 1,000

Valid:             920
Warnings:           45
Duplicates:         20
Invalid:            15

[Review Warnings]
[Review Duplicates]
[Review Invalid Records]
[Preview Import]
```

## **9.4 Validation details**

For each problematic record, display:

- Source row or record identifier.
- Field name.
- Original value.
- Validation result.
- Explanation.
- Recommended correction.
- Available actions.

## **9.5 Validation corrections**

Where supported, users may correct selected values within the import workflow.

The interface must clearly distinguish:

- Original source value.
- Proposed corrected value.
- Final imported value.

Corrections must be recorded in the import operation history.

## **9.6 Domain-specific validation**

Financial imports require stronger controls than ordinary descriptive data.

Examples:

- Opening debit and credit balances must satisfy accounting rules.
- Currency must be identified.
- Financial dates must be valid.
- Account references must resolve.
- Imported historical records must not be mistaken for new transactions.

The Finance service must perform authoritative validation.

# **10. Duplicate Detection & Conflict Resolution**

Imports frequently encounter records that already exist in Doku.

## **10.1 Duplicate detection**

Potential duplicate matching criteria:

| Data type    | Matching information                           |
| ------------ | ---------------------------------------------- |
| Products     | SKU, barcode, product identifier               |
| Customers    | Customer identifier, approved contact matching |
| Suppliers    | Supplier identifier and business details       |
| Employees    | Employee identifier                            |
| Branches     | Organisation identifiers and branch codes      |
| Documents    | File hash and metadata                         |
| Transactions | Source-system transaction identifier           |

Matching rules must be domain-specific.

A matching name alone should not automatically establish that two records represent the same person or business.

## **10.2 Duplicate resolution options**

Where supported, users may choose:

- Skip duplicate.
- Import as a separate record.
- Update selected fields.
- Merge using an approved merge process.
- Review manually.

Not all options are appropriate for every data category.

## **10.3 Conflict preview**

Example:

```
POTENTIAL DUPLICATE

Imported Product:
A4 Copier Paper

Existing Product:
A4 Copier Paper

Matching Information:
SKU: PAPER-A4-001

Available Actions:
[Skip]
[Review Existing Record]
[Update Supported Fields]
```

## **10.4 Protected records**

The system must not automatically merge or overwrite:

- Financial transactions.
- Protected audit records.
- Employee identity records.
- Records subject to legal hold.
- Records with unresolved relationships.
- Records where the user lacks authority.

## **10.5 Conflict audit**

The import operation should record:

- Duplicate detection method.
- Selected resolution.
- User or service responsible.
- Affected record identifiers.
- Final outcome.

# **11. Import Preview & Confirmation**

Before committing data, Doku must present a clear summary.

## **11.1 Import preview**

The preview should show:

- Data category.
- Source file.
- Total records.
- Valid records.
- Warning records.
- Invalid records.
- Potential duplicates.
- Records to be created.
- Records to be updated.
- Records to be skipped.
- Target organisation and branch.
- Import policy.

## **11.2 Change preview**

Example:

```
IMPORT PREVIEW

Data Category: Products
Target: Current Organisation
Source: products.xlsx

Expected Results:

New Products:       180
Updated Products:    20
Skipped Records:     15
Invalid Records:      5

Potential Impact:
• Product catalogue will be expanded.
• Opening stock will be created only where approved.
• Existing protected records will remain unchanged.

[Cancel] [Back] [Confirm Import]
```

## **11.3 Import confirmation**

Before starting the import, Doku should confirm:

- The selected data category.
- The target scope.
- The final record counts.
- Any overwrite or update behaviour.
- Whether opening balances or quantities will be affected.
- Whether the operation can be reversed.

## **11.4 Import execution**

Large imports should run as background jobs.

The interface should remain responsive and display progress.

## **11.5 Import completion**

The completion screen should show:

- Total records processed.
- Successful records.
- Updated records.
- Skipped records.
- Failed records.
- Warnings.
- Operation identifier.
- Completion time.

The user should be able to download or view an import report.

# **12. Export Centre**

The Export Centre allows authorised users to extract business information from Doku.

## **12.1 Export categories**

Potential export categories:

- Products.
- Inventory.
- Customers.
- Suppliers.
- Sales.
- Financial records.
- Expenses.
- Procurement.
- Printing jobs.
- Workforce records.
- Organisation information.
- Reports.
- Documents.
- Supported operational history.

The available categories depend on permissions and installed modules.

## **12.2 Export workflow**

```
SELECT DATA CATEGORY
        │
        ▼
SELECT EXPORT FORMAT
        │
        ▼
SELECT DATA SCOPE
        │
        ▼
SET FILTERS
        │
        ▼
SELECT FIELDS
        │
        ▼
PREVIEW EXPORT
        │
        ▼
CHECK PERMISSIONS
        │
        ▼
AUTHORISE EXPORT
        │
        ▼
GENERATE EXPORT
        │
        ▼
VERIFY FILE
        │
        ▼
PROVIDE SECURE ACCESS
```

## **12.3 Export wizard**

Recommended steps:

1. Select data category.
2. Select format.
3. Select organisation or branch.
4. Configure filters.
5. Select fields.
6. Review sensitive information.
7. Preview export.
8. Confirm export.
9. Generate file.
10. Review completion.

## **12.4 Export formats**

Recommended V1 formats:

| Format              | Use                                    |
| ------------------- | -------------------------------------- |
| CSV                 | Tabular data                           |
| XLSX                | Spreadsheet analysis                   |
| JSON                | Structured data exchange               |
| PDF                 | Human-readable reports                 |
| Doku Export Archive | Structured Doku data portability       |
| ZIP                 | Approved collections of exported files |

The availability of each format depends on the data category.

## **12.5 Export field selection**

Users should be able to select which fields to include where supported.

For example, a customer export might contain:

- Customer number.
- Customer name.
- Business name.
- Approved contact details.
- Customer category.
- Account status.

Sensitive fields should be excluded by default unless the user has a legitimate authorised requirement.

## **12.6 Export filters**

Potential filters:

- Date range.
- Branch.
- Department.
- Product category.
- Customer category.
- Transaction status.
- Supplier.
- Employee status.
- Record status.

The available filters must depend on the selected data category.

## **12.7 Export scope**

The interface must clearly identify whether an export covers:

- Current user's permitted records.
- Current branch.
- Selected branches.
- Entire organisation.
- Entire installation, where authorised.

## **12.8 Export privacy review**

Before generating sensitive exports, Doku should identify relevant personal and confidential information.

The user should see:

- Included sensitive categories.
- Excluded protected fields.
- Applicable access restrictions.
- Export destination.
- Retention considerations.

## **12.9 Export completion**

The completion screen should display:

- Export identifier.
- File name.
- File format.
- Record count.
- File size.
- Creation time.
- Destination.
- Verification status.

Exported files should be stored in an authorised location with appropriate access protection.

# **13. Doku Export Archive**

Doku should support a structured export format for moving business data between compatible Doku installations.

This is important for portability, migration and disaster recovery.

## **13.1 Archive purpose**

A Doku Export Archive may contain selected categories of:

- Organisation information.
- Products.
- Customers.
- Suppliers.
- Inventory records.
- Supported financial records.
- Documents.
- Business configuration.
- Data relationships.
- Metadata required for import.

It is not automatically equivalent to a complete database backup.

## **13.2 Archive types**

Potential archive types:

| Type                     | Purpose                                           |
| ------------------------ | ------------------------------------------------- |
| Selected Data Archive    | Selected business records                         |
| Organisation Archive     | Supported organisation information                |
| Branch Archive           | Supported branch information                      |
| Business Records Archive | Selected business data categories                 |
| Migration Archive        | Structured data prepared for transfer             |
| Full Installation Backup | Managed by Backup & Recovery, not ordinary export |

## **13.3 Archive manifest**

A Doku export archive should include a manifest identifying:

- Archive format version.
- Doku source version.
- Creation timestamp.
- Source installation reference.
- Export scope.
- Included data categories.
- Record counts.
- File inventory.
- Integrity information.
- Required import compatibility information.

## **13.4 Archive integrity**

Doku should verify archive integrity before allowing import.

The archive must be inspected for:

- Invalid structure.
- Missing required files.
- Corrupted content.
- Unsupported versions.
- Unexpected executable content.
- Integrity mismatches.

## **13.5 Compatibility**

The import workflow should check:

- Source Doku version.
- Target Doku version.
- Archive version.
- Data schema compatibility.
- Required components.
- Required migrations.

Unsupported archives must be rejected with a clear explanation.

# **14. Migration Centre**

Migration is more complex than ordinary import.

It involves transferring information from an existing system, installation or organisational structure into another supported environment.

## **14.1 Migration scenarios**

Potential scenarios:

### **A. Migration from spreadsheets**

Examples:

- Product catalogue.
- Customer list.
- Supplier list.
- Opening stock.
- Opening balances.

### **B. Migration from another business application**

Examples:

- POS records.
- Inventory information.
- Customer records.
- Supported financial data.

### **C. Migration from an older Doku installation**

Examples:

- Business records.
- Configuration.
- Documents.
- Organisation structure.
- Supported component data.

### **D. Migration between Doku installations**

Examples:

- Moving from one computer to another.
- Moving from a single-computer installation to a local server.
- Moving an organisation to a new installation.
- Transferring a branch to another authorised environment.

### **E. Organisation restructuring**

Examples:

- Moving branch records.
- Reassigning supported records.
- Consolidating organisation structures.

These scenarios require different procedures and permissions.

## **14.2 Migration wizard**

Recommended stages:

1. Select migration type.
2. Identify source system.
3. Identify target installation.
4. Establish migration scope.
5. Inspect source data.
6. Map data structures.
7. Validate compatibility.
8. Review conflicts.
9. Generate migration plan.
10. Approve migration.
11. Execute migration.
12. Verify results.
13. Confirm completion.

## **14.3 Migration dashboard**

The dashboard should display:

- Migration name.
- Source.
- Destination.
- Data categories.
- Current stage.
- Progress.
- Warnings.
- Errors.
- Responsible administrator.
- Start time.
- Last update.

## **14.4 Migration readiness assessment**

Before migration, Doku should assess:

- Source availability.
- Target readiness.
- Data quality.
- Storage requirements.
- Compatibility.
- Dependencies.
- Permissions.
- Backup availability.
- Expected downtime.
- Recovery strategy.

The readiness assessment should produce:

- Ready.
- Ready with warnings.
- Not ready.

## **14.5 Migration plan**

A migration plan should identify:

- Data included.
- Data excluded.
- Source-to-target mapping.
- Transformation rules.
- Conflict resolution policy.
- Dependencies.
- Expected operation sequence.
- Verification steps.
- Rollback or recovery options.

The user should review the plan before authorising execution.

# **15. Migration Execution & Verification**

## **15.1 Migration execution**

Migration should be performed through controlled backend operations.

The interface must display:

- Current stage.
- Completed stages.
- Active stage.
- Pending stages.
- Failed stages.
- Overall progress.

## **15.2 Migration stages**

Example:

```
MIGRATION: EXISTING BUSINESS RECORDS

[✓] Source inspection
[✓] Data mapping
[✓] Validation
[✓] Migration approval
[✓] Organisation records
[✓] Product records
[ ] Customer records
[ ] Supplier records
[ ] Inventory records
[ ] Final verification

Current Stage:
Customer Records

Status:
Processing
```

## **15.3 Migration verification**

After execution, Doku should compare:

- Source record counts.
- Imported record counts.
- Updated records.
- Skipped records.
- Failed records.
- Important financial totals where applicable.
- Referential integrity.
- File counts and integrity where applicable.

## **15.4 Verification report**

Example:

```
MIGRATION VERIFICATION

Products:
Source Records: 500
Imported:       500
Failed:           0

Customers:
Source Records: 300
Imported:       295
Skipped:          5

Inventory:
Source Records: 500
Imported:       500

Financial Records:
Verification: Requires Review

Overall Status:
Completed with Warnings
```

Counts must be calculated from actual migration results.

## **15.5 Source preservation**

For migrations from an existing business system, Doku should not automatically delete or alter the source data.

The original system should remain available until the business has verified the migration and decided to transition.

## **15.6 Migration completion**

A migration should only be labelled fully verified when its required verification checks have passed.

Possible final states:

- Completed and verified.
- Completed with warnings.
- Partially completed.
- Failed.
- Awaiting verification.
- Cancelled.

# **16. Financial Data Migration**

Financial information requires specialist treatment.

## **16.1 Supported financial migration categories**

Potential categories:

- Chart of accounts.
- Opening account balances.
- Customer receivables.
- Supplier payables.
- Historical sales.
- Historical expenses.
- Supported journal entries.
- Tax-related records where supported.
- Financial reporting history.

## **16.2 Financial migration controls**

Doku must validate:

- Currency.
- Reporting period.
- Account references.
- Debit and credit totals.
- Transaction dates.
- Opening balances.
- Customer and supplier references.
- Relevant financial classifications.

## **16.3 Opening balances**

Opening balances should be handled through a controlled Finance Centre workflow.

Doku must identify:

- Effective opening date.
- Currency.
- Account balances.
- Receivables.
- Payables.
- Cash balances.
- Inventory valuation where applicable.
- Balancing requirements.

## **16.4 Historical transactions**

Historical transactions must be distinguishable from transactions created through normal Doku operations.

The system should preserve:

- Original transaction date.
- Original source identifier.
- Migration date.
- Source system.
- Historical status.

## **16.5 Financial integrity**

Doku must not silently invent missing financial values or automatically alter balances to force a migration to pass.

Where source data is incomplete or inconsistent, the interface should explain the problem and require appropriate review.

# **17. Inventory & Product Migration**

## **17.1 Product import**

Supported information may include:

- Product name.
- SKU.
- Barcode.
- Category.
- Description.
- Unit of measurement.
- Purchase cost.
- Selling price.
- Tax classification where configured.
- Supplier reference.
- Product status.

## **17.2 Inventory import**

Potential information:

- Opening quantity.
- Storage location.
- Stock unit.
- Opening valuation.
- Batch information where supported.
- Stock condition where supported.

## **17.3 Inventory safeguards**

Doku must distinguish between:

- Product creation.
- Opening stock.
- Stock adjustment.
- Historical stock movement.
- Current stock position.

Importing a product catalogue must not automatically increase physical stock.

Opening stock should be a separate explicit operation.

## **17.4 Inventory validation**

Validation should identify:

- Invalid quantities.
- Missing product references.
- Unsupported units.
- Duplicate SKUs.
- Invalid cost values.
- Invalid locations.
- Inconsistent valuation information.

# **18. Customer, Supplier & Workforce Migration**

## **18.1 Customer migration**

Potential fields:

- Customer identifier.
- Customer name.
- Business name.
- Contact details.
- Customer category.
- Address.
- Account status.
- Approved credit information.
- Customer notes.

Sensitive fields should be handled according to privacy permissions.

## **18.2 Supplier migration**

Potential fields:

- Supplier identifier.
- Supplier name.
- Business details.
- Contact information.
- Address.
- Supplier category.
- Payment terms.
- Account status.

## **18.3 Workforce migration**

Workforce migration is more sensitive.

Potential information may include:

- Employee identifier.
- Employee name.
- Contact information.
- Employment status.
- Department.
- Existing role references.

Password credentials must not be imported as ordinary user profile data.

Doku accounts should be created through the Identity Service's approved onboarding process.

Permissions must not be granted automatically based only on imported role names.

## **18.4 Workforce safeguards**

The interface must require appropriate authority for workforce data operations.

Sensitive employee information must be restricted to authorised administrators.

# **19. Documents & File Migration**

Businesses may need to bring existing files into Doku.

## **19.1 Supported file categories**

Examples:

- Business documents.
- Customer documents.
- Supplier documents.
- Product images.
- Printing job files.
- Creative assets.
- Business templates.
- Historical reports.

## **19.2 File migration workflow**

```
SELECT SOURCE
      │
      ▼
INSPECT FILES
      │
      ▼
IDENTIFY FILE TYPES
      │
      ▼
CHECK SECURITY
      │
      ▼
SUGGEST CATEGORIES
      │
      ▼
PREVIEW DESTINATIONS
      │
      ▼
AUTHORISE TRANSFER
      │
      ▼
COPY FILES
      │
      ▼
VERIFY INTEGRITY
```

## **19.3 File classification**

Doku may suggest:

- File category.
- Suggested filename.
- Suggested destination.
- Related customer or supplier.
- Related printing job.
- Document type.

AI-generated classification suggestions must be reviewed where incorrect classification could expose confidential information or disrupt business records.

## **19.4 File safety**

Doku must:

- Inspect file types.
- Apply appropriate security checks.
- Treat external files as untrusted.
- Avoid automatically executing files.
- Preserve original files where possible.
- Verify transferred files.
- Record significant operations.

# **20. Data Operation History**

All significant import, export and migration operations should be recorded.

## **20.1 Operation history**

Display:

- Operation identifier.
- Operation type.
- Data category.
- Initiating user.
- Organisation and branch.
- Source.
- Destination.
- Start time.
- Completion time.
- Result.
- Record counts.

## **20.2 Operation details**

Each operation should provide:

- Summary.
- Processing stages.
- Validation results.
- Warnings.
- Errors.
- Affected record references.
- Execution logs.
- Verification results.
- Recovery information.

## **20.3 Operation statuses**

| Status                  | Meaning                                      |
| ----------------------- | -------------------------------------------- |
| Draft                   | Operation not submitted                      |
| Validating              | Data validation is underway                  |
| Awaiting Approval       | Approval is required                         |
| Queued                  | Waiting for execution                        |
| Processing              | Operation is running                         |
| Completed               | Operation completed                          |
| Completed with Warnings | Completed with unresolved warnings           |
| Partially Completed     | Some operations succeeded                    |
| Failed                  | Operation failed                             |
| Cancelled               | Operation was cancelled                      |
| Awaiting Verification   | Execution completed but verification remains |

## **20.4 Audit integration**

The operation history should reference protected audit records.

Users must not be able to alter protected audit records through this centre.

# **21. Recovery, Cancellation & Rollback**

Data operations can fail or produce unexpected results.

The interface must provide appropriate safeguards.

## **21.1 Cancellation**

Where technically safe, users should be able to cancel an operation before execution or during supported processing stages.

The interface must identify whether cancellation is:

- Immediate.
- Pending.
- Not supported.
- Unsafe at the current stage.

## **21.2 Import rollback**

An import may be reversible if the system can identify the exact records created or modified by that import.

Potential recovery actions:

- Remove records created by the import, where safe and authorised.
- Restore previous values for supported updates.
- Reconcile affected records.
- Refer the operation to an administrator.

Rollback must not delete records that have subsequently been used in live business transactions.

## **21.3 Export cancellation**

An export can generally be cancelled without changing source records.

Partially generated export files should be handled securely.

## **21.4 Migration recovery**

Migration recovery may require:

- Restoring the destination.
- Reversing supported migration operations.
- Re-running failed stages.
- Reconciling records.
- Restoring from backup.

The interface must not promise automatic rollback for every migration.

## **21.5 Recovery confirmation**

Before a recovery operation, display:

- Original operation.
- Selected recovery action.
- Affected records.
- Potential data loss.
- Dependencies.
- Required permissions.
- Backup status.

# **22. Permissions & Administrative Authority**

The Data Import, Export & Migration Centre must use the existing Identity, Organisation and Authority architecture.

## **22.1 Example roles**

| Role                       | Typical responsibility                                |
| -------------------------- | ----------------------------------------------------- |
| Business Owner             | Authorises major business data operations             |
| Organisation Administrator | Manages organisation data                             |
| Branch Administrator       | Manages permitted branch data                         |
| Finance Administrator      | Authorises financial imports and exports              |
| Inventory Administrator    | Manages product and stock imports                     |
| IT Officer                 | Manages technical migration and installation transfer |
| Data Migration Specialist  | Performs authorised migration work                    |
| Auditor                    | Reviews data operations                               |

These are role templates, not fixed identities.

## **22.2 Permission examples**

```
data_import.view
data_import.create
data_import.validate
data_import.execute

data_export.view
data_export.create
data_export.execute
data_export.sensitive

data_migration.view
data_migration.create
data_migration.validate
data_migration.approve
data_migration.execute

data_operations.cancel
data_operations.recover
data_operations.history.view

data_mapping.manage
data_archive.create
data_archive.import
```

The final permission catalogue must be reconciled with the Authority Service.

## **22.3 High-risk operations**

Additional approval may be required for:

- Large-scale financial imports.
- Workforce data imports.
- Sensitive customer data exports.
- Organisation-wide migration.
- Branch consolidation.
- Bulk record updates.
- Import operations that affect existing records.
- Destructive recovery operations.

## **22.4 Separation of duties**

Where appropriate, the person preparing a high-risk migration should not be the only person approving it.

The system should support independent review and approval.

# **23. Doku Assistant Integration**

Doku Assistant should make data operations easier to understand.

## **23.1 Conversational requests**

Examples:

- "Help me import my product spreadsheet."
- "How do I bring my customer list into Doku?"
- "Can I export my sales records?"
- "Show me which records failed validation."
- "Explain why these products are duplicates."
- "Help me migrate from my old POS system."
- "Prepare an export of my inventory."

## **23.2 Assistant capabilities**

The Assistant may:

- Explain import formats.
- Help identify source columns.
- Suggest field mappings.
- Explain validation errors.
- Summarise duplicate records.
- Explain migration readiness.
- Prepare an export configuration.
- Generate a migration plan for review.

## **23.3 Assistant restrictions**

The Assistant must not:

- Import data without authorisation.
- Export restricted data.
- Bypass validation.
- Automatically merge uncertain duplicates.
- Invent missing financial information.
- Alter protected records without approval.
- Claim a migration is complete without verification.

The Assistant may prepare and explain operations. Trusted backend services remain responsible for validation, authority and execution.

# **24. Notifications & Alerts**

The centre should integrate with the Notification, Activity Centre and Task Inbox.

Potential notifications:

- Import completed.
- Import failed.
- Validation requires attention.
- Migration awaiting approval.
- Export completed.
- Export generation failed.
- Migration partially completed.
- Verification required.
- Recovery operation completed.
- Data quality issue detected.

Notifications should include a link to the relevant operation.

# **25. Offline Behaviour**

Doku should support locally available data operations when internet connectivity is unavailable.

## **25.1 Offline capabilities**

Where supported:

- Import local files.
- Validate local records.
- Export locally available records.
- Generate local reports.
- Prepare migration plans.
- Review previous operation history.

## **25.2 Offline restrictions**

Some operations may require connectivity:

- External provider imports.
- Remote installation migration.
- Cloud storage exports.
- Remote licensing validation.
- Cross-installation synchronisation.

## **25.3 Offline operation status**

The interface must distinguish:

- Local operation available.
- Remote operation unavailable.
- Pending synchronisation.
- Waiting for remote approval.
- Operation completed locally.
- Operation not yet submitted remotely.

A locally completed export must not be confused with a successfully transferred remote export.

# **26. UI Component Design**

The centre should use the shared Doku V1 design system.

## **26.1 Main components**

| Component                 | Purpose                                     |
| ------------------------- | ------------------------------------------- |
| Data Operation Overview   | Summary of import/export/migration activity |
| Import Wizard             | Guided import process                       |
| Export Wizard             | Guided export process                       |
| Migration Wizard          | Guided migration process                    |
| File Selector             | Source file selection                       |
| File Inspection Panel     | Source file details                         |
| Data Preview Table        | Preview imported or exported records        |
| Field Mapping Editor      | Map source and destination fields           |
| Validation Summary        | Show data quality results                   |
| Duplicate Review Panel    | Resolve duplicate records                   |
| Conflict Resolution Panel | Review conflicting records                  |
| Operation Progress Panel  | Display processing progress                 |
| Migration Readiness Panel | Display migration assessment                |
| Operation History Table   | Display previous operations                 |
| Recovery Panel            | Show available recovery actions             |
| Data Privacy Review       | Show sensitive information implications     |

## **26.2 Data preview table**

The preview table should support:

- Column resizing.
- Sorting.
- Filtering.
- Row selection.
- Validation indicators.
- Source and destination value comparison.
- Pagination for large datasets.

## **26.3 Progress indicators**

Long-running operations should display:

- Current stage.
- Records processed.
- Successful records.
- Failed records.
- Remaining records where determinable.
- Estimated completion only when a reliable estimate exists.

Doku must not invent precise completion times.

# **27. KivyMD Implementation Requirements**

## **27.1 Architectural separation**

The KivyMD UI is responsible for presenting data operation workflows.

It must not independently implement authoritative business-data validation or persistence.

Recommended logical structure:

```
Doku Desktop Application
│
├── Data Import, Export & Migration Centre
│   ├── Centre Overview
│   ├── Import Wizard
│   ├── Export Wizard
│   ├── Migration Wizard
│   ├── Field Mapping Editor
│   ├── Validation Screens
│   ├── Conflict Resolution
│   ├── Operation Monitor
│   ├── Operation History
│   └── Recovery Screens
│
├── Presentation Layer
│   ├── View Models
│   ├── Wizard State
│   ├── Table Presentation
│   ├── Validation Presentation
│   └── Progress Presentation
│
├── API Client Layer
│   ├── Import API Client
│   ├── Export API Client
│   ├── Migration API Client
│   ├── Validation API Client
│   ├── File API Client
│   └── Audit API Client
│
└── Local Django Backend
    ├── Import Orchestration
    ├── Export Orchestration
    ├── Migration Orchestration
    ├── Data Validation
    ├── Mapping Service
    ├── Conflict Resolution
    ├── File Processing
    ├── Authority Integration
    └── Audit Integration
```

## **27.2 Backend responsibilities**

The backend must:

- Validate import requests.
- Validate export permissions.
- Manage mapping templates.
- Inspect source data.
- Enforce domain-specific validation.
- Identify conflicts.
- Create persistent operation records.
- Execute approved operations.
- Track progress.
- Support safe cancellation.
- Record operation results.
- Provide supported recovery mechanisms.

## **27.3 API endpoint proposals**

These are proposed endpoint groups and must be reconciled with the existing Doku V1 API specification.

```
/api/v1/data-operations/overview/
/api/v1/data-operations/
/api/v1/data-operations/{id}/
/api/v1/data-operations/{id}/status/
/api/v1/data-operations/{id}/cancel/
/api/v1/data-operations/{id}/report/

/api/v1/imports/
/api/v1/imports/{id}/inspect/
/api/v1/imports/{id}/mapping/
/api/v1/imports/{id}/validate/
/api/v1/imports/{id}/preview/
/api/v1/imports/{id}/execute/

/api/v1/exports/
/api/v1/exports/{id}/preview/
/api/v1/exports/{id}/execute/
/api/v1/exports/{id}/download/

/api/v1/migrations/
/api/v1/migrations/{id}/readiness/
/api/v1/migrations/{id}/plan/
/api/v1/migrations/{id}/approve/
/api/v1/migrations/{id}/execute/
/api/v1/migrations/{id}/verify/

/api/v1/data-mappings/
/api/v1/data-mappings/{id}/

/api/v1/data-operations/{id}/recovery/
```

These endpoints are illustrative planning proposals, not approved API contracts.

## **27.4 Background processing**

Large data operations must run as persistent background tasks.

The backend should support:

- Operation identifiers.
- Durable task state.
- Progress updates.
- Retry policies.
- Idempotency.
- Checkpoints where appropriate.
- Failure handling.
- Recovery procedures.

The UI should poll or subscribe to approved operation status updates without blocking the main application.

## **27.5 Idempotency**

Repeated requests must not accidentally import or migrate the same records multiple times.

The backend should use idempotency controls and source identifiers where appropriate.

# **28. Suggested Data Concepts**

The following are logical data concepts, not a final database schema.

| Concept                     | Purpose                                |
| --------------------------- | -------------------------------------- |
| DataOperation               | Common operation record                |
| ImportJob                   | Import-specific operation              |
| ExportJob                   | Export-specific operation              |
| MigrationJob                | Migration-specific operation           |
| DataSource                  | Identifies the source                  |
| DataDestination             | Identifies the destination             |
| DataMapping                 | Defines source-to-target mapping       |
| MappingTemplate             | Stores reusable mappings               |
| ValidationRun               | Records validation execution           |
| ValidationIssue             | Stores individual data issues          |
| DataConflict                | Represents a conflict                  |
| ConflictResolution          | Stores a resolution decision           |
| OperationProgress           | Tracks processing progress             |
| OperationResult             | Stores final outcomes                  |
| DataArchive                 | Represents a structured export archive |
| MigrationPlan               | Stores migration planning information  |
| MigrationVerification       | Stores verification results            |
| DataOperationAuditReference | Links to protected audit records       |

## **28.1 Data integrity requirements**

- Every significant operation must have a unique identifier.
- Operation state must be persistent.
- Source information must be retained where appropriate.
- Data mappings must be versioned.
- Validation results must be traceable.
- Record changes must be attributable to an operation.
- Sensitive values must not appear in ordinary logs.
- Failed operations must not be represented as successful.
- Duplicate execution must be prevented where possible.

# **29. Performance & Large Data Operations**

The centre must remain usable when handling large datasets.

## **29.1 Large import handling**

Doku should support:

- Streaming or chunked processing where appropriate.
- Background execution.
- Progress tracking.
- Controlled batch sizes.
- Memory-efficient file inspection.
- Persistent operation state.

## **29.2 Large export handling**

Exports should be generated without unnecessarily loading entire datasets into desktop memory.

## **29.3 User experience**

During large operations:

- The main UI remains responsive.
- Users can navigate to other workspaces.
- Operation progress remains accessible.
- Errors are reported clearly.
- Cancellation is supported where safe.

## **29.4 Resource limits**

The backend should enforce sensible limits for:

- File size.
- Record count.
- Processing duration.
- Memory usage.
- Attachment size.
- Concurrent operations.

Limits should be configurable according to deployment capability and must be communicated to the user.

# **30. Accessibility & Localisation**

The centre must follow Doku's accessibility and localisation specifications.

Requirements include:

- Keyboard navigation.
- Screen-reader-compatible controls.
- Accessible validation messages.
- Clear table headings.
- Text scaling.
- High-contrast support.
- Localised dates.
- Localised decimal formats.
- Localised currency display.
- Clear file-format explanations.
- Plain-language error messages.

Data conversion must never silently reinterpret currency or financial values because of regional formatting differences.

The source format and intended regional format should be identifiable during import.

# **31. V1 Scope Definition**

V1 should prioritise reliable business data import and export rather than attempting to support every possible external application.

## **31.1 V1 required capabilities**

| Capability                                      | Priority |
| ----------------------------------------------- | -------- |
| Data Centre overview                            | Required |
| CSV import                                      | Required |
| XLSX import                                     | Required |
| Basic JSON import where supported               | Basic    |
| Product import                                  | Required |
| Customer import                                 | Required |
| Supplier import                                 | Required |
| Opening inventory import                        | Required |
| Opening financial balance workflow              | Required |
| Field mapping                                   | Required |
| Import preview                                  | Required |
| Validation                                      | Required |
| Duplicate detection                             | Basic    |
| Conflict review                                 | Required |
| Import operation history                        | Required |
| CSV export                                      | Required |
| XLSX export                                     | Required |
| PDF report export                               | Required |
| Basic JSON export                               | Basic    |
| Export filtering                                | Required |
| Export permission enforcement                   | Required |
| Doku structured export archive                  | Basic    |
| Basic migration planning                        | Required |
| Migration from spreadsheets                     | Required |
| Migration between compatible Doku installations | Basic    |
| Operation progress                              | Required |
| Operation reports                               | Required |
| Audit integration                               | Required |
| Offline local imports and exports               | Basic    |

## **31.2 V1 deferred capabilities**

- Automated migration from numerous third-party business applications.
- Universal third-party database migration.
- Complex multi-branch consolidation.
- Full enterprise migration orchestration.
- Advanced data transformation designer.
- AI-assisted large-scale record reconciliation.
- Continuous external system replication.
- Automated cross-installation migration.
- Advanced historical financial reconstruction.
- Full multi-system integration migration.
- Complex migration rollback automation.

These features should remain possible within the architecture without delaying the first business pilot.

# **32. Acceptance Criteria**

## **32.1 Import**

- Users can select supported import categories.
- Users can select supported files.
- Doku can inspect supported file formats.
- Users can map source fields.
- Required fields are identified.
- Validation occurs before import.
- Validation errors are understandable.
- Users can preview the import.
- Import execution requires appropriate authority.
- Import results are recorded.

## **32.2 Export**

- Users can select export categories.
- Users can select supported formats.
- Users can apply available filters.
- Sensitive fields are appropriately protected.
- Export permissions are enforced.
- Export files are generated successfully.
- Export completion is verified where supported.
- Export activity is recorded.

## **32.3 Migration**

- Users can create a migration plan.
- Source and target are identifiable.
- Migration readiness is assessed.
- Data mappings are reviewable.
- Conflicts are identifiable.
- Migration requires appropriate approval.
- Progress is visible.
- Verification results are available.
- Failed operations are reported accurately.

## **32.4 Data integrity**

- Source data remains unchanged during ordinary imports.
- Existing business records are not silently overwritten.
- Duplicate handling is explicit.
- Financial data follows Finance service validation.
- Imported stock is distinguished from product creation.
- Historical transactions are distinguishable from new transactions.
- Operation history identifies affected records.

## **32.5 Security**

- Data operations enforce permissions.
- Scope restrictions are enforced.
- Sensitive exports are controlled.
- Files are inspected.
- Credentials are protected.
- Diagnostic and operation logs do not expose secrets.
- Administrative operations are auditable.

## **32.6 Reliability**

- Large operations do not freeze the UI.
- Operation state survives application restart.
- Duplicate requests are safely handled.
- Failed operations are identifiable.
- Supported cancellation works correctly.
- Recovery actions are appropriately protected.
- Offline and remote operation states are distinguishable.

# **33. Proposed Design Decisions Register**

The following decisions are proposals introduced by this specification.

| ID      | Proposed decision                              | Recommendation                    |
| ------- | ---------------------------------------------- | --------------------------------- |
| DIM-001 | Unified Data Import, Export & Migration Centre | Adopt                             |
| DIM-002 | Guided import wizard                           | Adopt                             |
| DIM-003 | Guided export wizard                           | Adopt                             |
| DIM-004 | Separate migration workflow                    | Adopt                             |
| DIM-005 | CSV and XLSX as priority V1 import formats     | Adopt                             |
| DIM-006 | Field mapping interface                        | Adopt                             |
| DIM-007 | Reusable mapping templates                     | Adopt                             |
| DIM-008 | Validation before import                       | Adopt                             |
| DIM-009 | Domain-specific validation                     | Adopt                             |
| DIM-010 | Explicit duplicate and conflict handling       | Adopt                             |
| DIM-011 | Import preview before execution                | Adopt                             |
| DIM-012 | Export field and scope selection               | Adopt                             |
| DIM-013 | Structured Doku export archive                 | Adopt                             |
| DIM-014 | Migration readiness assessment                 | Adopt                             |
| DIM-015 | Migration verification report                  | Adopt                             |
| DIM-016 | Persistent data operation history              | Adopt                             |
| DIM-017 | Background execution for large operations      | Adopt                             |
| DIM-018 | Controlled recovery and rollback               | Adopt where technically supported |
| DIM-019 | Conversational migration assistance            | Adopt                             |
| DIM-020 | Advanced third-party migration automation      | Future expansion                  |

# **34. Final Design Position**

The Data Import, Export & Migration Centre is a foundational capability for Doku's business onboarding, data ownership and long-term portability.

It must make it practical for businesses to move from manual records, spreadsheets and existing software into Doku.

It must also ensure that businesses can export their information and migrate between supported Doku environments without unnecessary restrictions.

The centre connects:

- Business onboarding.
- Product and inventory setup.
- Customer and supplier management.
- Financial opening balances.
- Historical business records.
- Document and file migration.
- Installation transfers.
- Organisation restructuring.
- Data portability.

Its most important responsibilities are:

1. Make importing business information accessible.
2. Validate information before it enters live systems.
3. Prevent silent overwrites and uncontrolled duplicate creation.
4. Make exports understandable and useful.
5. Support controlled migration between systems.
6. Preserve business data ownership.
7. Provide traceable and recoverable operations.

The centre must remain domain-aware. Inventory, Finance, Customers, Procurement and other services retain responsibility for their own data integrity.

The Data Import, Export & Migration Centre coordinates the process through approved APIs and workflows.

**The final design principle is that businesses should be able to enter Doku with their existing information, operate confidently and retain meaningful control over their data throughout their relationship with the platform.**

**End of Document**

```

**Next logical document:** `DOKU_V1_BACKUP_AND_RECOVERY_CENTRE_UI_SPECIFICATION.md` — the user-facing environment for backup monitoring, backup policies, verification, restoration, recovery planning and business continuity. It will build on the existing Backup and Disaster Recovery engineering specification while keeping backup operations distinct from ordinary data exports.
```