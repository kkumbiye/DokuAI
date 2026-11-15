
# DOKU V1
# DATA IMPORT, EXPORT AND MIGRATION SPECIFICATION

Version: 1.0
Status: Baseline Implementation Specification
Company: DokuAI
Product: Doku
Release: V1.0

---

# TABLE OF CONTENTS

1. Introduction
2. Objectives
3. Data Ownership and Portability Principles
4. Data Import and Export Architecture
5. Supported Data Sources
6. Supported Import Formats
7. Data Import Categories
8. Data Import Centre
9. Import Workflow
10. File Upload and Inspection
11. Data Mapping
12. Data Validation
13. Duplicate Detection
14. Data Cleaning and Transformation
15. Import Preview and Approval
16. Import Execution
17. Import Failure and Recovery
18. Export Architecture
19. Supported Export Formats
20. Export Categories
21. Export Workflow
22. Financial Data Export
23. Inventory and Product Export
24. Customer and Supplier Export
25. Printing and Document Export
26. Full Business Data Export
27. Data Migration from Existing Systems
28. Manual Record Migration
29. Spreadsheet Migration
30. Migration from Other Software
31. Migration Integrity and Reconciliation
32. Data Security and Privacy
33. Audit and Accountability
34. Import and Export Permissions
35. Data Retention and Deletion
36. Backup and Restore Relationship
37. Testing and Quality Assurance
38. Acceptance Criteria
39. Implementation Roadmap

---

# 1. INTRODUCTION

Doku is designed to serve businesses with different operating models and different levels of digital maturity.

Some businesses may already use:

- Microsoft Excel.
- Google Sheets.
- Other spreadsheet applications.
- POS systems.
- Inventory software.
- Accounting software.
- Customer management systems.
- Manual exercise books.
- Printed records.
- Paper invoices and receipts.

Doku must support practical migration from these environments.

## 1.1 Purpose

This document defines:

1. How existing data enters Doku.
2. How imported data is validated.
3. How records are mapped into Doku.
4. How duplicate records are handled.
5. How data can be exported.
6. How businesses migrate from existing systems.
7. How migration integrity is verified.
8. How businesses retain control of their information.

## 1.2 Scope

The initial V1 scope includes:

- CSV import and export.
- Spreadsheet-based data preparation.
- Product imports.
- Customer imports.
- Supplier imports.
- Opening inventory imports.
- Basic financial opening balances.
- Sales and reporting exports.
- Backup and full data export support.
- Import preview and validation.

Advanced integrations with external business applications may be introduced later.

## 1.3 Core Principle

A business must be able to bring its information into Doku and retrieve its information from Doku.

Data portability is a fundamental platform capability, not an optional convenience.

---

# 2. OBJECTIVES

## 2.1 Accessibility

Businesses with limited technical experience must be able to import information through guided workflows.

## 2.2 Accuracy

Imported information must be validated before it becomes business data.

## 2.3 Transparency

Users must understand:

- What information is being imported.
- Where it will be stored.
- What changes will occur.
- Which records failed validation.
- Whether existing records will be affected.

## 2.4 Data Preservation

Migration must not silently overwrite or discard important records.

## 2.5 Portability

Businesses must be able to export their information in usable formats.

## 2.6 Traceability

Every significant import and export operation must be recorded.

---

# 3. DATA OWNERSHIP AND PORTABILITY PRINCIPLES

## 3.1 Business Data Ownership

The business retains ownership and control of its business records.

DokuAI provides the software and services used to manage those records.

## 3.2 No Unnecessary Data Lock-In

Doku must not deliberately make it difficult for a business to retrieve its information.

## 3.3 Open and Usable Formats

Prefer widely supported formats where practical.

Examples:

- CSV.
- JSON.
- PDF.
- XLSX where appropriate.

## 3.4 Export Completeness

An export must clearly state what it includes and excludes.

A report export is not equivalent to a complete business data export.

## 3.5 Migration Transparency

Users must be informed about:

- Unsupported source information.
- Mapping decisions.
- Data transformations.
- Missing information.
- Potentially inaccurate source records.

## 3.6 Privacy

Private business data must remain within the authorised business environment unless the business explicitly authorises a permitted transfer.

Doku Prime must not receive unrestricted private customer business data.

---

# 4. DATA IMPORT AND EXPORT ARCHITECTURE

## 4.1 Architecture Overview

Doku Desktop
      |
      v
Data Import and Export Centre
      |
      v
Import/Export API
      |
      v
Data Transfer Services
      |
      +------------------------+
      |                        |
      v                        v
Import Validation       Export Preparation
      |                        |
      v                        v
Data Mapping            Data Selection
      |                        |
      v                        v
Approval                Export Generation
      |                        |
      v                        v
Domain Services         Secure File Output
      |
      v
Business Database

## 4.2 Architectural Responsibilities

### Desktop

Provides the guided user interface.

### Import/Export API

Receives import and export requests and enforces permissions.

### Data Transfer Services

Manage file inspection, parsing, mapping and export generation.

### Validation Services

Check imported records against Doku's business rules.

### Domain Services

Create or update business records through approved business operations.

### Export Services

Retrieve authorised information and produce output files.

## 4.3 Import Boundary

Import operations must not bypass business domain services.

For example, an inventory import must create valid stock records through inventory services rather than directly manipulating database balances.

## 4.4 Processing Modes

V1 should support:

- Small synchronous imports.
- Background processing for larger files.
- Background export generation where needed.

Long-running operations must provide progress information.

---

# 5. SUPPORTED DATA SOURCES

## 5.1 Initial Sources

Doku V1 should support data from:

- Excel spreadsheets saved as CSV.
- Other CSV files.
- Manually prepared spreadsheets.
- Existing Doku exports.
- Approved structured JSON files.

## 5.2 Future Sources

Potential future integrations include:

- Other POS systems.
- Accounting systems.
- Inventory management software.
- CRM platforms.
- E-commerce systems.
- External supplier catalogues.
- Other business applications.

These require individual integration specifications.

## 5.3 Paper Records

Paper records may be converted into digital information through:

- Manual entry.
- Spreadsheet preparation.
- OCR-assisted extraction.
- Document scanning.

OCR results must be reviewed before being imported as authoritative business records.

---

# 6. SUPPORTED IMPORT FORMATS

## 6.1 CSV

CSV is the primary initial import format.

It is suitable for:

- Products.
- Customers.
- Suppliers.
- Opening stock.
- Selected transaction records.

## 6.2 XLSX

Spreadsheet import may be supported after the required parser and security controls are validated.

The system must not execute spreadsheet macros.

## 6.3 JSON

JSON may be used for structured Doku data transfer.

It is particularly useful for application integrations and future migration tools.

## 6.4 PDF

PDF is not a general structured data import format.

Doku may use OCR and extraction tools to assist with specific document types.

Extracted values must be reviewed before becoming authoritative records.

## 6.5 Unsupported Formats

Unsupported files must be rejected with a useful explanation.

Do not attempt to execute uploaded files.

---

# 7. DATA IMPORT CATEGORIES

## 7.1 Product Catalogue

Fields may include:

- Product name.
- SKU.
- Barcode.
- Description.
- Category.
- Unit of measure.
- Cost price.
- Selling price.
- Tax classification.
- Reorder level.
- Active status.

## 7.2 Customers

Fields may include:

- Customer name.
- Customer type.
- Contact information.
- Address.
- Customer reference.
- Credit settings where supported.

Sensitive customer information must be handled appropriately.

## 7.3 Suppliers

Fields may include:

- Supplier name.
- Contact person.
- Phone.
- Email.
- Address.
- Supplier reference.
- Payment terms.

## 7.4 Opening Inventory

Fields may include:

- Product reference.
- Quantity.
- Storage location.
- Unit cost.
- Opening date.
- Supporting reference.

Opening inventory must be recorded as a controlled opening balance operation.

It must not be represented as an ordinary sale or purchase unless the source transaction genuinely supports that interpretation.

## 7.5 Financial Opening Balances

Potential imports include:

- Cash balances.
- Bank balances.
- Customer receivables.
- Supplier payables.
- Inventory valuation.
- Other approved opening balances.

Financial opening balances require reconciliation and proper accounting treatment.

## 7.6 Historical Transactions

Historical sales, expenses and payments may be imported only through a specifically designed migration process.

They must not be casually inserted as current transactions.

The migration must distinguish historical information from new Doku transactions.

---

# 8. DATA IMPORT CENTRE

## 8.1 Purpose

The Data Import Centre provides one location for guided imports.

## 8.2 Main Interface Areas

### Import Overview

Displays:

- Recent imports.
- Import status.
- Failed imports.
- Completed imports.
- Pending approvals.

### Import Catalogue

Available import types:

- Products.
- Customers.
- Suppliers.
- Opening inventory.
- Opening financial balances.
- Supported historical records.

### Import Wizard

Guides users through each import stage.

### Validation Report

Displays:

- Valid records.
- Invalid records.
- Warnings.
- Duplicates.
- Missing information.

### Import History

Displays completed and failed import operations.

## 8.3 User Experience

The import process should be understandable to users who have never worked with databases.

Use clear language and examples.

Avoid requiring users to understand technical database field names.

---

# 9. IMPORT WORKFLOW

## 9.1 Standard Workflow

Select Import Type
       |
       v
Select Source File
       |
       v
Inspect File
       |
       v
Map Columns
       |
       v
Validate Records
       |
       v
Review Duplicates
       |
       v
Preview Changes
       |
       v
Authorise Import
       |
       v
Execute Import
       |
       v
Verify Results
       |
       v
Generate Import Report

## 9.2 Import Session

Every import should have an import session identifier.

The session records:

- Initiating user.
- Business context.
- Import category.
- Source filename.
- File checksum.
- Import time.
- Mapping configuration.
- Validation results.
- Execution results.
- Approval information.

## 9.3 Import Status

Suggested states:

CREATED
FILE_SELECTED
INSPECTING
MAPPING
VALIDATING
AWAITING_REVIEW
AWAITING_APPROVAL
IMPORTING
COMPLETED
COMPLETED_WITH_WARNINGS
FAILED
CANCELLED

## 9.4 Import History

Users should be able to inspect previous imports.

---

# 10. FILE UPLOAD AND INSPECTION

## 10.1 File Selection

Users should be able to select a file from supported local storage locations.

## 10.2 File Inspection

Before parsing, Doku should inspect:

- File extension.
- File size.
- File type.
- Encoding.
- Structure.
- Number of rows where applicable.
- Column headings.

Do not trust file extensions alone to establish file type.

## 10.3 File Size

Set configurable limits for import file size and record count.

Large imports should use background processing.

## 10.4 File Safety

Files must be treated as untrusted input.

Controls should include:

- File type validation.
- Size limits.
- Safe parsing.
- Protection against malformed content.
- No automatic macro execution.
- No automatic execution of embedded content.

## 10.5 Source Preservation

The original source file should remain unchanged.

Where permitted, preserve a protected copy or checksum for import traceability.

Retention must be configurable and must not create unnecessary privacy risks.

---

# 11. DATA MAPPING

## 11.1 Purpose

Different systems use different column names and structures.

Mapping translates source fields into Doku fields.

## 11.2 Example

Source spreadsheet:

Item Name | Code | Price | Stock

Doku fields:

Product Name | SKU | Selling Price | Opening Quantity

## 11.3 Mapping Interface

The user should be able to:

- Select a Doku destination field.
- Map a source column.
- Ignore an unnecessary column.
- Set a default value where permitted.
- Preview mapped records.

## 11.4 Automatic Suggestions

Doku may suggest mappings based on:

- Column names.
- Data types.
- Sample values.
- Previously approved mappings.

Automatic suggestions must not be treated as confirmed mappings.

## 11.5 Mapping Templates

Allow users to save approved mapping templates.

Templates may be reused for future imports from the same source.

## 11.6 Mapping Validation

Required fields must be mapped before import can proceed.

---

# 12. DATA VALIDATION

## 12.1 Validation Objectives

Every imported record must be checked against the destination module's rules.

## 12.2 Validation Categories

### Required Field Validation

Check mandatory information.

### Data Type Validation

Check numbers, dates, text and identifiers.

### Business Rule Validation

Check business-specific requirements.

### Reference Validation

Check whether related categories, products or suppliers exist.

### Financial Validation

Check monetary values, currency and accounting constraints.

### Inventory Validation

Check quantities, units and opening stock rules.

## 12.3 Validation Results

Each row should receive one of:

VALID
WARNING
INVALID
DUPLICATE

## 12.4 Validation Report

The report should identify:

- Row number.
- Field.
- Problem.
- Severity.
- Recommended correction.

## 12.5 No Silent Correction

Doku may suggest corrections but must not silently alter important values.

For example, an invalid price must not be changed automatically to zero.

---

# 13. DUPLICATE DETECTION

## 13.1 Purpose

Prevent accidental duplication of business records.

## 13.2 Duplicate Matching

Possible matching fields include:

Products:
- SKU.
- Barcode.
- Product reference.

Customers:
- Customer identifier.
- Approved contact matching rules.

Suppliers:
- Supplier identifier.
- Approved supplier matching rules.

## 13.3 Duplicate Categories

- Exact duplicate.
- Potential duplicate.
- Existing record.
- Conflicting record.

## 13.4 Duplicate Handling Options

Depending on the import type:

- Skip.
- Review manually.
- Update permitted fields.
- Create a new record.

## 13.5 Protected Records

Financial and posted transaction records must not be casually overwritten through ordinary import operations.

## 13.6 User Approval

Ambiguous matches require review.

---

# 14. DATA CLEANING AND TRANSFORMATION

## 14.1 Purpose

Imported information may contain inconsistent formatting.

Doku may help standardise data before import.

## 14.2 Examples

- Removing unnecessary whitespace.
- Standardising date formats.
- Normalising phone number formatting.
- Converting approved currency representations.
- Mapping category names.
- Standardising unit labels.

## 14.3 Transformation Preview

Show the original value and proposed transformed value.

## 14.4 User Control

Important transformations must be reviewable.

Do not silently change:

- Prices.
- Quantities.
- Currency.
- Financial dates.
- Tax classifications.
- Customer credit balances.

## 14.5 AI-Assisted Cleaning

Doku Intelligence may recommend data cleaning.

AI recommendations must be distinguishable from deterministic validation.

The user must approve changes that materially affect business records.

---

# 15. IMPORT PREVIEW AND APPROVAL

## 15.1 Preview

Before import, show:

- Number of records.
- Records to create.
- Records to update.
- Records to skip.
- Invalid records.
- Potential duplicates.
- Warnings.

## 15.2 Approval

The import operation must be authorised according to the user's permissions.

Sensitive imports may require higher authority.

## 15.3 Approval Details

Record:

- Approving user.
- Approval time.
- Import session.
- Import category.
- Approved operation.

## 15.4 Import Confirmation

The confirmation must clearly describe the changes that will occur.

---

# 16. IMPORT EXECUTION

## 16.1 Execution Rules

Imports must use the appropriate domain services.

Examples:

- Product imports use product services.
- Inventory imports use inventory services.
- Customer imports use customer services.
- Financial imports use finance services.

## 16.2 Transaction Handling

Use database transactions where appropriate.

Large imports may be processed in controlled batches.

## 16.3 Partial Import

Partial import behaviour must be explicit.

For example, Doku may import valid rows while reporting invalid rows.

The user must be informed before execution if partial completion is possible.

## 16.4 Idempotency

Import operations must be protected against accidental repeated execution.

A repeated request must not create duplicate records simply because the client timed out.

## 16.5 Progress

Large imports should report:

- Total records.
- Processed records.
- Successful records.
- Failed records.
- Remaining records.

## 16.6 Completion

After execution, Doku should generate an import summary.

---

# 17. IMPORT FAILURE AND RECOVERY

## 17.1 Failure Handling

If an import fails:

- Record the failure.
- Preserve the source file where authorised.
- Record successful and failed batches.
- Avoid misleading completion status.
- Provide a recovery path.

## 17.2 Retry

Retries must not duplicate previously successful records.

## 17.3 Reversal

Where appropriate, Doku may provide an import reversal operation.

However, reversal must consider whether imported records have subsequently been used.

For example, a product that has already been included in a completed sale cannot simply be deleted without considering transaction history.

## 17.4 Import Rollback

Rollback is appropriate only when the system can safely identify and reverse the affected changes.

Financial and stock movements require controlled reversal rules.

## 17.5 Recovery Report

Provide:

- Import session identifier.
- Successful records.
- Failed records.
- Reversed records where applicable.
- Remaining unresolved records.

---

# 18. EXPORT ARCHITECTURE

## 18.1 Purpose

Export allows businesses to retrieve their information.

## 18.2 Export Principles

Exports must be:

- Authorised.
- Traceable.
- Clearly scoped.
- Securely generated.
- Usable outside Doku.

## 18.3 Export Workflow

Select Export Category
       |
       v
Select Records or Period
       |
       v
Select Format
       |
       v
Validate Permissions
       |
       v
Prepare Export
       |
       v
Generate File
       |
       v
Verify Output
       |
       v
Save or Deliver File

## 18.4 Export Scope

Users must understand whether the export contains:

- Selected records.
- A date range.
- A particular business branch.
- A complete module.
- The entire business dataset.

## 18.5 Export History

Record significant export operations.

---

# 19. SUPPORTED EXPORT FORMATS

## 19.1 CSV

Suitable for:

- Products.
- Customers.
- Suppliers.
- Stock reports.
- Sales summaries.
- Expense records.

## 19.2 XLSX

Suitable for:

- Business analysis.
- Spreadsheet reporting.
- Structured tabular exports.

## 19.3 PDF

Suitable for:

- Reports.
- Invoices.
- Receipts.
- Statements.
- Printable business documents.

PDF is a presentation format, not a complete machine-readable data backup.

## 19.4 JSON

Suitable for:

- Structured data transfer.
- API integrations.
- Future migration tools.
- Programmatic processing.

## 19.5 Native Backup

A complete Doku backup must preserve the information required to restore the business environment.

It is distinct from an ordinary report or CSV export.

---

# 20. EXPORT CATEGORIES

## 20.1 Products

Export:

- Product identifiers.
- Names.
- SKUs.
- Barcodes.
- Categories.
- Prices.
- Units.
- Active status.

## 20.2 Customers

Export authorised customer information and relevant account history.

## 20.3 Suppliers

Export supplier records and relevant procurement information.

## 20.4 Inventory

Export:

- Stock balances.
- Stock movements.
- Inventory valuation.
- Storage locations.
- Stocktake records.

## 20.5 Sales

Export:

- Sales records.
- Items sold.
- Payments.
- Discounts.
- Returns.
- Refunds.

## 20.6 Finance

Export:

- Expenses.
- Cashbook records.
- Receivables.
- Payables.
- Journal entries.
- Financial reports.

## 20.7 Printing

Export:

- Printing job records.
- Job details.
- Quotations.
- Customer documents.
- Production history where authorised.

## 20.8 Administration

Export appropriate:

- User records.
- Role definitions.
- Selected configuration.
- Audit reports.

Passwords, tokens and private encryption keys must never be included in ordinary exports.

---

# 21. EXPORT WORKFLOW

## 21.1 User Selection

The user selects:

- Data category.
- Date range.
- Business context.
- Output format.
- Destination.

## 21.2 Permission Check

The backend verifies that the user is authorised to export the requested information.

## 21.3 File Generation

The export service retrieves records through approved data access services.

## 21.4 Output Verification

Verify:

- File creation.
- Expected structure.
- Record counts.
- Encoding.
- Output completeness.

## 21.5 Export Completion

Display:

- Export filename.
- Export time.
- Export category.
- Number of records.
- Warnings.
- Destination.

---

# 22. FINANCIAL DATA EXPORT

## 22.1 Financial Accuracy

Financial exports must preserve:

- Currency.
- Decimal precision.
- Transaction dates.
- References.
- Debit and credit relationships.
- Transaction status.

## 22.2 Financial History

Posted financial transactions must retain their historical meaning.

Exports must not silently convert reversals or adjustments into ordinary transactions.

## 22.3 Reconciliation

Where appropriate, include:

- Opening balances.
- Closing balances.
- Transaction totals.
- Reconciliation status.

## 22.4 Financial Export Permissions

Financial data exports may require additional authority.

---

# 23. INVENTORY AND PRODUCT EXPORT

## 23.1 Product Data

Export product identities and catalogue details.

## 23.2 Stock Data

Distinguish:

- Current stock balance.
- Historical stock movement.
- Opening stock.
- Adjustments.
- Reserved stock where supported.

## 23.3 Valuation

State the valuation method and reporting date.

Do not present an unexplained stock value without its underlying calculation context.

## 23.4 Reimport Compatibility

Where practical, provide a standard Doku import template for exported product data.

Reimport must still undergo validation.

---

# 24. CUSTOMER AND SUPPLIER EXPORT

## 24.1 Customer Export

Support authorised exports of:

- Customer profiles.
- Contact information.
- Account balances.
- Transaction history.
- Relevant communication records.

## 24.2 Supplier Export

Support:

- Supplier profiles.
- Contact information.
- Purchase history.
- Outstanding balances.
- Payment history.

## 24.3 Privacy

Do not include more personal information than the selected export requires.

---

# 25. PRINTING AND DOCUMENT EXPORT

## 25.1 Printing Records

Support export of:

- Job registers.
- Job status history.
- Quotations.
- Receipts.
- Customer job details.

## 25.2 Generated Documents

Allow authorised users to export generated documents in supported formats.

## 25.3 Original Files

Where a business has uploaded original customer files, export access must respect file ownership, permissions and retention rules.

## 25.4 Document Integrity

Preserve original files where possible.

Do not silently replace original files with OCR-extracted or AI-modified versions.

---

# 26. FULL BUSINESS DATA EXPORT

## 26.1 Purpose

Provide a comprehensive way for a business to retrieve its Doku information.

## 26.2 Full Export Contents

Depending on the selected scope, a full export may include:

- Business identity and configuration.
- Organisation structure.
- Users and role definitions, excluding credentials.
- Products and categories.
- Customers.
- Suppliers.
- Inventory records.
- Stock movements.
- Sales.
- Payments.
- Orders.
- Printing jobs.
- Procurement.
- Financial records.
- Reports and settings.
- Audit records.
- Uploaded documents.
- Data relationships.
- Export manifest.

## 26.3 Export Manifest

The export should contain a manifest describing:

- Export version.
- Doku version.
- Business identifier.
- Export date.
- Included data categories.
- Excluded categories.
- File inventory.
- Schema version.
- Integrity checksums.

## 26.4 Restore Compatibility

Full exports should be designed to support future Doku restoration and migration.

## 26.5 Credentials and Secrets

Full exports must not include:

- User passwords.
- Session tokens.
- API secrets.
- Private encryption keys.
- Code-signing keys.

Secrets must be recreated or securely provisioned during restoration.

## 26.6 Export Protection

Full business exports may contain highly sensitive information.

Provide suitable protection, such as encrypted export archives where supported.

Encryption keys must be managed separately from the exported archive.

---

# 27. DATA MIGRATION FROM EXISTING SYSTEMS

## 27.1 Purpose

Migration transfers business information from an existing operating environment into Doku.

## 27.2 Migration Types

### Initial Migration

Moves existing business information into a new Doku installation.

### Incremental Migration

Transfers additional records after the initial migration.

### System Replacement

Replaces an existing business application with Doku.

### Business Expansion

Moves or consolidates data from multiple locations or systems.

## 27.3 Migration Planning

Before migration:

1. Identify the source system.
2. Identify the data categories.
3. Determine available export formats.
4. Assess data quality.
5. Define mapping rules.
6. Identify unsupported records.
7. Prepare backup.
8. Agree on the migration date.
9. Establish reconciliation procedures.

## 27.4 Migration Cutover

The migration plan must define when the old system stops accepting new business transactions and Doku becomes the active system.

Where simultaneous operation is required, establish a controlled process to avoid duplicate or conflicting transactions.

## 27.5 Historical Data

Determine whether historical data will be:

- Imported as complete transactions.
- Imported as summary balances.
- Preserved as external archives.
- Migrated selectively.

The decision depends on source quality, business requirements and accounting needs.

---

# 28. MANUAL RECORD MIGRATION

## 28.1 Business Reality

Some businesses may not have structured digital records.

Their information may exist in:

- Exercise books.
- Printed invoices.
- Receipt books.
- Stock cards.
- Customer debt books.
- Supplier ledgers.

## 28.2 Assisted Migration

Doku should provide templates and guided data entry for these businesses.

## 28.3 Initial Information

Recommended starting information:

- Product catalogue.
- Current stock.
- Customer records.
- Supplier records.
- Customer outstanding balances.
- Supplier outstanding balances.
- Cash and bank opening balances.

## 28.4 Historical Transactions

Not every historical transaction must be recreated.

For a business moving from manual records, it may be more practical to preserve old records as archives and establish reconciled opening balances in Doku.

## 28.5 Review

The business owner or authorised person should review opening figures before activation.

---

# 29. SPREADSHEET MIGRATION

## 29.1 Purpose

Spreadsheets are likely to be a common source of existing business information.

Doku should make spreadsheet migration approachable.

## 29.2 Template Library

Provide downloadable templates for:

- Products.
- Customers.
- Suppliers.
- Opening stock.
- Opening receivables.
- Opening payables.

## 29.3 Template Guidance

Each template should explain:

- Required columns.
- Optional columns.
- Expected formats.
- Example values.
- Validation rules.

## 29.4 Spreadsheet Preparation

Doku may provide a preparation assistant that identifies:

- Missing values.
- Duplicate records.
- Inconsistent dates.
- Invalid prices.
- Inconsistent categories.
- Invalid quantities.

## 29.5 Import Preview

The user must review the prepared data before import.

## 29.6 Formula Handling

Spreadsheet formulas must not be executed as part of import.

Where a spreadsheet contains calculated values, import the validated displayed values or request a clean CSV export.

---

# 30. MIGRATION FROM OTHER SOFTWARE

## 30.1 Integration Strategy

Each external software system requires an individual migration adapter or documented file mapping.

## 30.2 Source Assessment

Evaluate:

- Export capability.
- Data model.
- Field definitions.
- Identifier formats.
- Historical transaction support.
- Data quality.
- Licensing and access restrictions.

## 30.3 Migration Adapters

A migration adapter should translate source records into Doku's import model.

It must not bypass Doku's domain services.

## 30.4 Source-Specific Rules

Do not assume two systems use identical meanings for:

- Stock quantity.
- Cost price.
- Sales date.
- Tax.
- Customer balance.
- Transaction status.

These definitions must be verified.

## 30.5 Future Migration Library

Doku may eventually maintain a library of supported migration profiles for common business systems.

Each profile must be versioned and tested.

---

# 31. MIGRATION INTEGRITY AND RECONCILIATION

## 31.1 Purpose

Migration must preserve the meaning of business information.

## 31.2 Record Counts

Compare source and destination counts.

Example:

Source Products: 500
Imported Products: 497
Skipped Products: 2
Failed Products: 1

The difference must be explained.

## 31.3 Financial Reconciliation

Compare:

- Opening cash.
- Bank balances.
- Customer receivables.
- Supplier payables.
- Historical totals where migrated.

Financial differences must be investigated.

## 31.4 Inventory Reconciliation

Compare:

- Product counts.
- Quantities.
- Storage locations.
- Opening stock value.
- Unit cost assumptions.

## 31.5 Migration Sign-Off

The migration should be formally reviewed by an authorised business representative.

## 31.6 Migration Report

The final report should include:

- Source system.
- Migration date.
- Imported categories.
- Source record counts.
- Imported record counts.
- Failed records.
- Skipped records.
- Reconciliation results.
- Known limitations.
- Approval details.

---

# 32. DATA SECURITY AND PRIVACY

## 32.1 Import Security

Treat all imported files as untrusted.

## 32.2 Export Security

Verify permissions before exporting sensitive information.

## 32.3 Temporary Files

Protect temporary import and export files.

Clean up temporary files according to controlled retention rules.

## 32.4 Encryption

Protect sensitive exports where appropriate.

## 32.5 Data Transfer

External transfers must use secure channels.

## 32.6 Doku Prime

Doku Prime must not receive private business records through import/export operations unless a specific, authorised service design explicitly permits a limited transfer.

Ordinary import and export operations remain local to the business environment.

---

# 33. AUDIT AND ACCOUNTABILITY

## 33.1 Import Audit

Record:

- User.
- Import session.
- Source file reference.
- Import type.
- Approval.
- Result.
- Time.

## 33.2 Export Audit

Record:

- User.
- Export category.
- Export scope.
- Format.
- Time.
- Result.

Avoid recording the full contents of sensitive exports in audit records.

## 33.3 Migration Audit

Record:

- Migration source.
- Migration profile.
- Mapping configuration.
- Reconciliation results.
- Approval.
- Completion status.

## 33.4 Audit Protection

Import and export audit records must be protected from unauthorised modification.

---

# 34. IMPORT AND EXPORT PERMISSIONS

## 34.1 Permission Categories

Separate permissions should exist for:

- Import products.
- Import customers.
- Import suppliers.
- Import inventory.
- Import financial balances.
- Export customer data.
- Export financial data.
- Export complete business data.
- Perform system migration.

## 34.2 Authority

Business owners may delegate these permissions according to organisational policy.

## 34.3 Approval Requirements

High-impact operations may require approval.

Examples:

- Large opening inventory imports.
- Financial opening balances.
- Full business exports.
- Migration cutover.

## 34.4 Separation of Duties

Where appropriate, the person preparing a financial migration should not be the sole person approving its reconciliation.

---

# 35. DATA RETENTION AND DELETION

## 35.1 Import File Retention

Imported source files should be retained only as long as necessary for traceability or business requirements.

## 35.2 Export Retention

Generated exports may contain sensitive information.

Doku should provide appropriate controls for temporary export files.

## 35.3 Deletion

Deleting an import source file must not automatically delete successfully imported business records.

Deleting an export file must not affect the underlying business data.

## 35.4 Business Record Retention

Business record retention must follow the applicable legal and operational requirements.

The system should not invent retention periods without verification.

---

# 36. BACKUP AND RESTORE RELATIONSHIP

## 36.1 Distinction

Import/export and backup/restore are related but different capabilities.

Import/export transfers selected business information.

Backup/restore preserves and recovers the application environment.

## 36.2 Backup

A backup should preserve the information required to recover Doku.

## 36.3 Restore

A restore must validate:

- Backup integrity.
- Application compatibility.
- Schema compatibility.
- Business identity.
- Recovery destination.

## 36.4 Export Does Not Replace Backup

A CSV export of products and customers cannot replace a full business backup.

## 36.5 Migration from Backup

A verified Doku backup may serve as the starting point for moving an installation to another computer.

---

# 37. TESTING AND QUALITY ASSURANCE

## 37.1 Import Tests

Test:

- Valid CSV.
- Invalid CSV.
- Incorrect encoding.
- Missing required fields.
- Duplicate records.
- Invalid prices.
- Invalid quantities.
- Large files.
- Malformed files.
- Partial imports.
- Repeated imports.

## 37.2 Export Tests

Test:

- CSV output.
- XLSX output where supported.
- PDF output.
- JSON output.
- Date filtering.
- Permission enforcement.
- Full export completeness.

## 37.3 Migration Tests

Test:

- Product migration.
- Customer migration.
- Supplier migration.
- Opening stock migration.
- Financial opening balances.
- Record reconciliation.
- Migration failure recovery.

## 37.4 Security Tests

Test:

- Untrusted file handling.
- File size restrictions.
- Permission enforcement.
- Sensitive export protection.
- Temporary file cleanup.
- Secret exclusion.

## 37.5 Data Integrity Tests

Verify that imported records follow the same business rules as records created manually in Doku.

---

# 38. ACCEPTANCE CRITERIA

The V1 data transfer capability is acceptable when:

## Import

- CSV files can be inspected.
- Columns can be mapped.
- Records can be validated.
- Duplicates can be reviewed.
- Users can preview changes.
- Imports use domain services.
- Import history is recorded.

## Export

- Products can be exported.
- Customers can be exported.
- Suppliers can be exported.
- Inventory can be exported.
- Sales and reports can be exported.
- Financial data can be exported with appropriate permissions.

## Migration

- Opening information can be migrated.
- Record counts can be reconciled.
- Failed records are reported.
- Migration approval is recorded.

## Security

- Files are treated as untrusted.
- Sensitive data is protected.
- Export permissions are enforced.
- Private business data remains under business control.

## Recovery

- Failed imports can be investigated.
- Repeated imports do not create uncontrolled duplicates.
- Data recovery procedures are documented.

---

# 39. IMPLEMENTATION ROADMAP

## PHASE 1 — BASIC IMPORT

Implement:

- CSV file selection.
- File inspection.
- Product import.
- Customer import.
- Supplier import.
- Column mapping.
- Validation.
- Import preview.

Deliverable:

Basic Data Import Centre.

## PHASE 2 — INVENTORY MIGRATION

Implement:

- Opening stock import.
- Unit validation.
- Cost validation.
- Inventory reconciliation.
- Opening balance controls.

Deliverable:

Initial inventory migration capability.

## PHASE 3 — EXPORT

Implement:

- Product CSV export.
- Customer CSV export.
- Supplier CSV export.
- Inventory export.
- Sales export.
- Basic financial exports.

Deliverable:

Core Data Export Centre.

## PHASE 4 — FINANCIAL MIGRATION

Implement:

- Opening balances.
- Receivables.
- Payables.
- Reconciliation.
- Approval controls.

Deliverable:

Controlled financial opening migration.

## PHASE 5 — FULL BUSINESS PORTABILITY

Implement:

- JSON structured export.
- Full business export.
- Export manifest.
- Integrity checks.
- Restore compatibility.

Deliverable:

Comprehensive Doku data portability.

## PHASE 6 — MIGRATION INTELLIGENCE

Implement:

- Spreadsheet preparation assistant.
- Mapping recommendations.
- OCR-assisted paper record migration.
- Source-specific migration adapters.

Deliverable:

Assisted business migration experience.

---

# FINAL DATA MANAGEMENT PRINCIPLES

1. Businesses own and control their information.
2. Import operations must validate data before use.
3. Import must not bypass business rules.
4. Important changes must be previewed and authorised.
5. Financial and inventory records require special integrity controls.
6. Export formats must be usable outside Doku.
7. Full data export must be distinct from ordinary reports.
8. Migration must include reconciliation.
9. AI may assist with data preparation but must not silently invent or alter business facts.
10. Doku must not create unnecessary data lock-in.

Doku should make moving from manual records or another business application into a structured digital environment manageable, transparent and safe.

A business should be able to adopt Doku without losing the history and information that helped build that business.

END OF DOCUMENT

DOKUAI
DOKU V1 DATA IMPORT, EXPORT AND MIGRATION SPECIFICATION
