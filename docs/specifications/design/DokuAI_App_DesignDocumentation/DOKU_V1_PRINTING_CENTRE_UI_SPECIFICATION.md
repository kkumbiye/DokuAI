# **DOKU V1 PRINTING CENTRE UI SPECIFICATION**



Doku V1

UI Design Specification

Proposed design



**Suggested filename:** `DOKU_V1_PRINTING_CENTRE_UI_SPECIFICATION.md`

**Document status:** Proposed specification\
**Product:** Doku\
**Company:** DokuAI\
**Platform:** Doku V1 Desktop Application\
**Primary UI:** KivyMD\
**Backend:** Django REST Framework\
**Initial business profile:** Stationery & Printing

## **1. Purpose**

The Doku Printing Centre is the central workspace for managing printing, photocopying, scanning and document-production services within a business.

It should provide a unified workflow from the moment a customer submits a document or requests a service until the job is produced, checked, paid for and collected.

The Printing Centre must not behave like a basic print-dialog window. It is a business operations environment that connects customer service, quotations, production, inventory, POS, finance and reporting.

Its primary objectives are to:

1. Receive and register customer print jobs.
2. Store and manage customer-supplied files safely.
3. Inspect documents and identify relevant production requirements.
4. Estimate costs and generate quotations.
5. Obtain customer approval before production when required.
6. Organise production queues.
7. Assign jobs to suitable printers and operators.
8. Track production progress.
9. Record material consumption accurately.
10. Conduct quality checks.
11. Complete payments and customer collection.
12. Maintain a complete history of each job.

**Core principle:** Every printing job should have a traceable lifecycle, from customer request to final delivery.

## **2. Design philosophy**

The Printing Centre will follow the same design language as the Doku Command Centre, POS Terminal and Inventory Centre.

It must feel like part of one unified business operating environment.

### **2.1 Design principles**

- **Workflow-oriented:** Jobs move through clearly defined operational stages.
- **Customer-centred:** Customer details and job history are easily accessible.
- **Production-aware:** Operators can see what needs to be produced and when.
- **Financially connected:** Quotations, payments, expenses and revenue remain traceable.
- **Inventory-connected:** Paper, ink, toner and other materials are accounted for.
- **Permission-controlled:** Employees can only perform actions authorised by their roles.
- **Exception-aware:** Failed prints, damaged materials, machine problems and customer changes are recorded.
- **Offline-capable:** Essential local printing workflows should continue during internet outages.
- **Auditable:** Important actions and changes are recorded.

### **2.2 Interface consistency**

The Printing Centre will reuse the global Doku application shell:

1. Navigation Panel
2. Global Command Bar
3. Main Workspace
4. Notification and Activity Centre
5. Doku Assistant

The Printing Centre introduces its own internal navigation and production-specific components without replacing the global interface.

# **3. Printing Centre workspace layout**

[Production Management Made Effortless | YoPrint](https://images.openai.com/static-rsc-4/_9HW6VG1yU4MO461V6aqZg09vxDZRwN9Ax8VYyf5bJ5BPwctCZ6t1-3m_8rwwzw8QQ3JbILYIpMYXglL0a0gZ9Gco4pvu6kN4dSlTAoKK4m7JvrCWk7GqIAdB27fEDclBFdRt7QvGfVS-8qFTXjVKjS1003nBLSrk14Coz8bjvI?purpose=inline)

[yoprint.com](https://www.yoprint.com/production-management-for-print-shops?utm_source=chatgpt.com)

The Printing Centre is organised into seven main interface regions.

| Region                  | Purpose                                   |
| ----------------------- | ----------------------------------------- |
| Printing Navigation     | Access printing functions                 |
| Printing Command Bar    | Search jobs and initiate actions          |
| Production Overview     | Show workload and operational performance |
| Job Queue               | Display active and incoming jobs          |
| Job Details Panel       | Show selected job information             |
| Production Activity     | Show live operational updates             |
| Doku Printing Assistant | Provide intelligent assistance            |

### **3.1 Printing Navigation**

The internal navigation panel contains:

- Printing Overview
- All Print Jobs
- New Print Job
- Production Queue
- Quotations
- Customer Approvals
- Quality Control
- Completed Jobs
- Scanning Centre
- Printers and Equipment
- Materials and Consumption
- Printing Reports
- Printing Settings

Navigation items are permission-controlled.

For example, a printing operator may access the Production Queue and Quality Control but may not access pricing configuration or financial reports.

### **3.2 Printing Command Bar**

The command bar provides quick access to common operations.

**Primary actions:**

- New Print Job
- New Quotation
- Receive Files
- Start Scanning
- Search Jobs
- Find Customer

**Contextual actions:**

When a job is selected, the available actions change according to its status and the employee's permissions.

Examples:

- Edit Job
- Approve Quotation
- Assign Operator
- Assign Printer
- Start Production
- Pause Production
- Record Material Usage
- Complete Quality Check
- Mark Ready for Collection
- Process Payment

Actions that change financial records or production states must be authorised by the backend.

# **4. Printing Overview**

[getapp.co.uk](https://www.getapp.co.uk/software/114005/e-pro?utm_source=chatgpt.com)

The Printing Overview is the primary landing page for employees working in printing operations.

It should immediately answer:

- How many jobs are waiting?
- Which jobs are currently being produced?
- Which jobs are delayed?
- Which jobs need customer approval?
- Which jobs are ready for collection?
- Are printers available?
- Are important materials running low?

### **4.1 KPI cards**

The top section contains operational summary cards.

| KPI                    | Description                                     |
| ---------------------- | ----------------------------------------------- |
| Jobs Received Today    | Jobs registered during the current business day |
| Awaiting Approval      | Quotations or proofs waiting for customers      |
| Waiting for Production | Approved jobs not yet started                   |
| In Production          | Jobs currently being produced                   |
| Quality Check          | Jobs awaiting inspection                        |
| Ready for Collection   | Completed jobs awaiting collection              |
| Overdue Jobs           | Jobs exceeding their expected completion time   |
| Completed Today        | Jobs successfully completed today               |

KPI cards should be interactive. Selecting one opens the corresponding filtered job list.

### **4.2 Operational alerts**

A dedicated attention area displays:

- Printer unavailable.
- Printer error reported.
- Low paper stock.
- Low toner or ink.
- Jobs approaching deadlines.
- Jobs awaiting customer approval.
- Failed production attempts.
- Jobs requiring reprinting.
- Uncollected completed jobs.

Alerts must distinguish between verified device information and manually reported information.

For example, if a printer does not provide reliable device-status integration, Doku must not claim that it has independently verified the printer's condition.

### **4.3 Printing workload perspectives**

The Printing Overview provides three perspectives.

**Overview**

General operational status and workload.

**Production**

Jobs waiting, being processed, and approaching deadlines.

**Attention**

Exceptions, delayed jobs, equipment issues and pending approvals.

These perspectives follow the same interaction philosophy used in the Command Centre.

# **5. Print Job Management**

The Print Job Management module is the foundation of the Printing Centre.

Every customer request that requires a managed printing or document-production service should have a unique Print Job record.

### **5.1 Print Job identity**

Each job should receive a unique reference number.

Example:

`PRN-2026-000125`

The reference should be generated by the backend, not by the desktop UI.

Each job contains:

| Field                     | Description                                     |
| ------------------------- | ----------------------------------------------- |
| Job ID                    | Internal unique identifier                      |
| Job Number                | Human-readable reference                        |
| Customer                  | Customer or walk-in customer                    |
| Job Type                  | Printing, photocopying, scanning, binding, etc. |
| Description               | Job summary                                     |
| Submitted Files           | Customer-supplied documents                     |
| Quantity                  | Copies or requested production quantity         |
| Production Specifications | Paper, colour, size and finishing               |
| Quotation                 | Estimated or approved price                     |
| Status                    | Current workflow stage                          |
| Priority                  | Normal, urgent or scheduled                     |
| Assigned Operator         | Responsible employee                            |
| Assigned Printer          | Selected production device                      |
| Expected Completion       | Target completion time                          |
| Actual Completion         | Recorded completion time                        |
| Payment Status            | Unpaid, partial, paid, refunded                 |
| Collection Status         | Awaiting collection or collected                |

### **5.2 Job types**

V1 should support the following job categories:

- Document printing
- Photocopying
- Colour printing
- Black-and-white printing
- Scanning
- Document reproduction
- Basic document formatting
- Basic binding and finishing services, where configured
- Other custom printing services

The system must allow business owners to configure the services they actually provide.

It should not assume that every stationery business offers the same services.

### **5.3 Job list interface**

[Production Management Made Effortless | YoPrint](https://images.openai.com/static-rsc-4/Wcp6K6KTBWVrEGRQzAD_MSy4Fq4Qi5ZoQDJL3kQ3F0T6f2zIn0jreI2JlAFeo8hw4b9Ru53WD07QGDsY0wKdnT51uDxZZYJD2WAxM2O5wVx-tzsO67IqZlxYPFyo0rQ1WpE4RCc7akCS890mZghtiFMNIaSaFt44sAoCU4-bX80?purpose=inline)

[yoprint.com](https://www.yoprint.com/production-management-for-print-shops?utm_source=chatgpt.com)

The job list should display:

| Column          | Information                      |
| --------------- | -------------------------------- |
| Job Number      | Unique job reference             |
| Customer        | Customer name                    |
| Job Description | What is being produced           |
| Job Type        | Printing, scanning, photocopying |
| Quantity        | Number of copies or units        |
| Status          | Current workflow state           |
| Priority        | Normal or urgent                 |
| Assigned To     | Responsible operator             |
| Due Time        | Expected completion              |
| Payment         | Payment status                   |

Users can:

- Search by job number.
- Search by customer.
- Filter by status.
- Filter by job type.
- Filter by assigned employee.
- Filter by date.
- Sort by deadline.
- Open job details.
- Export permitted job reports.

The list must support pagination and efficient loading for businesses with large job histories.

# **6. New Print Job Intake**

[Ordering - PrintingCenterUSA](https://images.openai.com/static-rsc-4/ZAItv7ZEJDyBX_5btCEBAKJhaONSMcpDykvvSeX4epfYPaNj4lNQBkECB81zcyCDkj1tc6RaDhXvqfqCSf3JcuYsaCaAn9bebG0Vr0W-pNa6xguvKH0zUj281BWdloobgPtEoUtfTF-P2PVGgcQhrWl_cseKW7jj5tpciNz4xvI?purpose=inline)

[printingcenterusa.com](https://www.printingcenterusa.com/help-center/knowledge-base/ordering-ordering/?utm_source=chatgpt.com)

New Print Job is one of the most important interfaces in the Printing Centre.

It must be simple enough for a front-counter employee to register a job quickly while still collecting the information required for accurate production.

### **6.1 Intake workflow**

The proposed intake workflow contains six stages:

1. Customer
2. Files
3. Print Requirements
4. Production Options
5. Quotation
6. Confirmation

A progress indicator shows the current stage.

Users should be able to move backwards and correct information without losing previously entered data.

### **6.2 Customer selection**

The employee can:

- Select an existing customer.
- Search by customer name.
- Search by phone number.
- Register a new customer.
- Continue as a walk-in customer.

Customer information may include:

- Customer name.
- Contact number.
- Email address, if provided.
- Customer account reference.
- Existing account balance, where authorised.
- Previous printing jobs.

For privacy, the employee should only see customer information permitted by their role.

### **6.3 File submission**

The Files section allows employees to attach customer documents.

Supported V1 file types should be configurable, with an initial focus on:

- PDF
- DOCX
- DOC
- XLSX
- XLS
- PPTX
- PPT
- JPG
- JPEG
- PNG
- TIFF

The system should not accept executable files as printing documents.

For each submitted file, display:

- File name.
- File type.
- File size.
- Upload or import status.
- Page count, when available.
- Inspection status.
- File processing errors, if any.

Files can be imported from:

- Local computer storage.
- Connected removable storage.
- A configured scanning workflow.
- Other explicitly supported Doku file sources.

File import must use the System Guardian's safe file-handling principles.

### **6.4 File safety and storage**

Customer files are business records and must be handled carefully.

The system should:

- Validate file extensions and actual file content.
- Apply configured file-size limits.
- Prevent automatic execution of submitted files.
- Use safe document-rendering and inspection processes.
- Restrict file access to authorised employees.
- Keep file access records where appropriate.
- Store files in managed application storage.
- Support backup and recovery.
- Allow configured retention and deletion policies.

The system must not expose customer files to Doku Prime or external AI providers without an authorised, disclosed and permitted data-transfer process.

# **7. Document Inspection and Analysis**

This module examines submitted documents before production.

Its purpose is to help employees understand what they are about to print and detect potential problems before wasting paper, toner or time.

[CDES Print Help | College of Design](https://images.openai.com/static-rsc-4/rmg0hcYJx4mnGvFdBLJx9FsqpELm421jLj70qLXZqqe6eoDAE0HBWSRq06M6FlGXnYxcJFroGDYdWK1zwuuHiE4Edgq6PyZDszJKQW1MO4thorsqJ2FoxoBDSas8MNwkR5005Aa_9ghSK91dUc10mQhpUByoGDJhzLkWVK878Qg?purpose=inline)

[design.umn.edu](https://design.umn.edu/cdes-print-help?utm_source=chatgpt.com)

### **7.1 V1 inspection information**

Where supported by the file format and inspection engine, Doku should identify:

| Property            | Purpose                                              |
| ------------------- | ---------------------------------------------------- |
| File Name           | Identify the document                                |
| Page Count          | Determine number of pages                            |
| Page Dimensions     | Identify page size                                   |
| Orientation         | Portrait or landscape                                |
| Colour Information  | Colour or monochrome content indicators              |
| Document Format     | PDF, DOCX, image, etc.                               |
| File Size           | Estimate handling requirements                       |
| Page Range          | Select pages for production                          |
| Embedded Fonts      | Identify potential rendering issues                  |
| Image Resolution    | Flag potentially poor-quality images                 |
| Password Protection | Identify documents that cannot be inspected normally |

Some properties may not be available for every file type.

For example, a DOCX file may require conversion to PDF or another inspection representation before page count and final page dimensions can be determined reliably.

Doku must clearly distinguish:

- Detected information.
- Estimated information.
- User-provided information.
- Information that could not be determined.

### **7.2 Document preview**

The employee should be able to preview the document before creating a quotation.

Preview features:

- Page navigation.
- Zoom in and out.
- Fit page.
- Fit width.
- Rotate preview.
- Page thumbnails.
- Page-range selection.
- Document warnings.

V1 does not need a complete professional PDF editor.

The preview should primarily help employees inspect the document and identify production requirements.

### **7.3 Intelligent document warnings**

Doku may identify:

- Mixed page sizes.
- Unexpected landscape pages.
- Very large documents.
- Low-resolution images.
- Password-protected files.
- Potentially blank pages.
- Unsupported fonts or rendering problems.
- Pages with unusual dimensions.

Warnings should be informational unless the problem makes production unsafe or impossible.

Doku must not silently modify customer documents.

### **7.4 Document inspection engine**

Proposed internal architecture:

```
Submitted File
     |
     ▼
File Validation
     |
     ▼
Safe Inspection Worker
     |
     ├── File Type Detection
     ├── Metadata Extraction
     ├── Page Count
     ├── Page Dimensions
     ├── Orientation Detection
     ├── Colour Inspection
     └── Preview Generation
     |
     ▼
Inspection Result
     |
     ▼
Employee Review
```

Document inspection should run outside the normal Django request-processing path when it is computationally expensive.

# **8. Print Specifications and Production Options**

After inspecting the document, the employee specifies how it should be produced.

### **8.1 Production settings**

The interface should support:

**Paper**

- Paper size.
- Paper type.
- Paper weight, where configured.
- Paper source or tray, where supported.

**Colour**

- Black and white.
- Colour.
- Automatic, if supported.

**Layout**

- Portrait.
- Landscape.
- Single-sided.
- Double-sided, if supported.

**Pages**

- All pages.
- Selected page range.
- Selected individual pages.

**Copies**

- Number of copies.
- Collation.
- Copies per document.

**Finishing**

- Stapling.
- Binding.
- Lamination.
- Folding.
- Cutting.
- Other configured services.

Not every option will be available on every printer or for every service.

### **8.2 Capability-aware settings**

Doku must distinguish between:

1. Settings supported by the selected printer.
2. Settings supported by the operating system's printer driver.
3. Services configured by the business.
4. Manually performed production steps.

For example, a printer may support duplex printing, while another may not.

The interface must not present unsupported hardware capabilities as available options.

### **8.3 Printer selection**

[Logistics | Vasion](https://images.openai.com/static-rsc-4/jBdi4YgT0EbRMcJ9-A3WWSxbuEb_J7asFmk4g7oHNAMMdNx17SOLrA9a2aH3qDBRfIlmGQvin2MaDejUlvg6GkcUuTTx8erSItQmqAySjaBqdEGwR_N0O94Q65p22ijzV-HZEEpA7XsTKQ-poSPGpDlLT4sGimau-X6FgcSdWAo?purpose=inline)

[vasion.com](https://vasion.com/industries/logistics/?utm_source=chatgpt.com)

The employee can select from registered printing devices.

The printer list should display:

- Printer name.
- Device location.
- Connection status, if available.
- Supported paper sizes, if known.
- Colour capability, if known.
- Duplex capability, if known.
- Availability status.
- Current reported errors, if supported.

A printer can be registered even if Doku cannot obtain detailed device information.

In that situation, the employee may configure its capabilities manually.

**Important V1 limitation:** Printer integration must be designed around operating-system printing interfaces and available drivers. Doku must not assume a universal printer control protocol or guarantee detailed status monitoring across all models.

# **9. Quotation and Pricing Estimation**

The Quotation module calculates the proposed customer price before production.

[capterra.com.sg](https://www.capterra.com.sg/software/156934/wsc-printer?utm_source=chatgpt.com)

### **9.1 Pricing components**

The quotation engine may consider:

- Number of pages.
- Number of copies.
- Paper size.
- Paper type.
- Colour or monochrome.
- Single-sided or double-sided.
- Printing service price.
- Finishing services.
- Manual labour.
- Other configured charges.
- Applicable taxes, where correctly configured.

The business owner configures pricing rules.

Doku should not hardcode one universal printing price list.

### **9.2 Example pricing calculation**

The following is an illustrative example, not a recommended PNG market price.

| Item                  | Quantity | Unit price | Total      |
| --------------------- | -------- | ---------- | ---------- |
| Black-and-white pages | 100      | K0.50      | K50.00     |
| Colour pages          | 10       | K2.00      | K20.00     |
| Binding               | 1        | K10.00     | K10.00     |
| **Total**             |          |            | **K80.00** |

The system should calculate totals using deterministic backend business logic.

AI may explain the quotation but must not independently invent or override the official price.

### **9.3 Quotation controls**

Employees with the appropriate authority can:

- Create quotations.
- Apply permitted discounts.
- Adjust approved pricing exceptions.
- Add service charges.
- Set quotation expiry dates.
- Generate printable quotations.

All manual price changes should be recorded.

Discounts exceeding an employee's authority must be submitted for approval.

### **9.4 Quotation states**

Proposed states:

- Draft
- Issued
- Awaiting Customer
- Approved
- Rejected
- Expired
- Cancelled

A quotation must retain its original version and history when revised.

# **10. Customer Approval**

Not every job requires formal approval, but Doku must support it.

Customer approval may be required when:

- A quotation exceeds a configured amount.
- A document requires significant formatting.
- The customer requests a proof.
- The production specification has changed.
- A reprint or additional charge is proposed.

### **10.1 Approval interface**

The employee can display:

- Quotation summary.
- Document preview, where appropriate.
- Production specifications.
- Estimated completion time.
- Terms and conditions.
- Approval status.

### **10.2 Approval methods**

V1 should support:

- Employee-recorded verbal approval.
- Physical customer signature, where supported by the business workflow.
- Printed quotation acceptance.
- Other manually recorded approval evidence.

If a customer approves verbally, the employee records who received the approval and when.

Doku must not falsely represent an employee-entered approval as an independently authenticated digital signature.

### **10.3 Approval rules**

A job requiring customer approval cannot enter production until the required approval is recorded.

Internal management approval and customer approval are separate concepts.

For example:

- Customer approves the quotation.
- Manager approves an exceptional discount.

Both approvals may be necessary for the same job.

# **11. Production Queue**

[Home](https://images.openai.com/static-rsc-4/R9PM_aun6breFOp9Mt6jb64YwVJExOmutjeODakKrHU7UwxhNI7L55L-xH3rqwNAvCX7YsocEqD4kwfXpZ_4QeJ-pttQ6SXtt0vl9a1Ipeq73beSnBF7Db2maOoJC5-UpET_pOOCT145XCfHJg5tLWpT3J_SsgU_OJ178XNlJeI?purpose=inline)

[corebridge.net](https://www.corebridge.net/?utm_source=chatgpt.com)

The Production Queue is the operational centre for printing employees.

It shows all jobs that are ready for production, currently being produced or awaiting the next production step.

### **11.1 Queue views**

The Printing Centre should offer:

**List View**

A detailed table of production jobs.

**Board View**

A workflow board showing jobs grouped by production status.

**Schedule View**

Jobs organised by expected completion time.

**Operator View**

Jobs assigned to a particular employee.

### **11.2 Production cards**

Each job card should display:

- Job number.
- Customer.
- Job description.
- Number of pages and copies.
- Colour or monochrome.
- Paper size.
- Priority.
- Due time.
- Assigned printer.
- Assigned operator.
- Current production stage.

### **11.3 Queue prioritisation**

Doku should support:

- Normal priority.
- High priority.
- Urgent priority.
- Scheduled production.

Priority changes must be permission-controlled and logged.

AI may recommend queue ordering based on deadlines, estimated duration and available equipment, but must not silently override authorised employee decisions.

### **11.4 Production assignment**

An authorised employee can assign:

- Operator.
- Printer.
- Production location.
- Expected completion time.

A job can be reassigned when equipment becomes unavailable or a production problem occurs.

Reassignment should not erase previous assignments from the job history.

# **12. Production Workflow**

The production process must be clearly represented.

### **12.1 Proposed job lifecycle**

\#chatgpt-mermaid-\_r_2ii\_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_2ii\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_2ii\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_2ii\_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-\_r_2ii\_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_2ii\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_2ii\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_2ii\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_2ii\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_2ii\_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_2ii\_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_2ii\_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-\_r_2ii\_ p{margin:0;}#chatgpt-mermaid-\_r_2ii\_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_2ii\_ .label text,#chatgpt-mermaid-\_r_2ii\_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .node rect,#chatgpt-mermaid-\_r_2ii\_ .node circle,#chatgpt-mermaid-\_r_2ii\_ .node ellipse,#chatgpt-mermaid-\_r_2ii\_ .node polygon,#chatgpt-mermaid-\_r_2ii\_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .rough-node .label text,#chatgpt-mermaid-\_r_2ii\_ .node .label text,#chatgpt-mermaid-\_r_2ii\_ .image-shape .label,#chatgpt-mermaid-\_r_2ii\_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-\_r_2ii\_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .rough-node .label,#chatgpt-mermaid-\_r_2ii\_ .node .label,#chatgpt-mermaid-\_r_2ii\_ .image-shape .label,#chatgpt-mermaid-\_r_2ii\_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-\_r_2ii\_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_2ii\_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_2ii\_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_2ii\_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-\_r_2ii\_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-\_r_2ii\_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_2ii\_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_2ii\_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-\_r_2ii\_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-\_r_2ii\_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-\_r_2ii\_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-\_r_2ii\_ .icon-shape,#chatgpt-mermaid-\_r_2ii\_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-\_r_2ii\_ .icon-shape p,#chatgpt-mermaid-\_r_2ii\_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-\_r_2ii\_ .icon-shape .label rect,#chatgpt-mermaid-\_r_2ii\_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-\_r_2ii\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_2ii\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_2ii\_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_2ii\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_2ii\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_2ii\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_2ii\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_2ii\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_2ii\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_2ii\_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-\_r_2ii\_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-\_r_2ii\_ .node tspan[font-weight="normal"],#chatgpt-mermaid-\_r_2ii\_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-\_r_2ii\_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .node rect,#chatgpt-mermaid-\_r_2ii\_ .node circle,#chatgpt-mermaid-\_r_2ii\_ .node ellipse,#chatgpt-mermaid-\_r_2ii\_ .node polygon,#chatgpt-mermaid-\_r_2ii\_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_2ii\_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-\_r_2ii\_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-\_r_2ii\_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-\_r_2ii\_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-\_r_2ii\_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}Job ReceivedFile InspectionQuotation PreparedCustomer Approval Required?Awaiting ApprovalReady for ProductionRejected or CancelledProduction AssignedIn ProductionProduction Successful?Production ExceptionQuality CheckQuality Passed?CompletedAwaiting Payment orCollectionCollectedYesApprovedRejectedNoNoRetryReprintYesNoYes

### **12.2 Job statuses**

| Status               | Meaning                                     |
| -------------------- | ------------------------------------------- |
| Received             | Customer request registered                 |
| Inspecting           | Submitted files being inspected             |
| Quoted               | Quotation prepared                          |
| Awaiting Approval    | Customer approval required                  |
| Approved             | Required approval obtained                  |
| Ready for Production | Job may enter the production queue          |
| Assigned             | Operator or printer assigned                |
| In Production        | Production has started                      |
| Paused               | Production temporarily stopped              |
| Exception            | Production encountered a problem            |
| Quality Check        | Output awaiting inspection                  |
| Reprint Required     | Output failed inspection                    |
| Completed            | Production passed quality checks            |
| Awaiting Collection  | Customer has not collected the job          |
| Collected            | Job handed to customer                      |
| Cancelled            | Job cancelled                               |
| Rejected             | Customer rejected the quotation or proposal |

Payment status and collection status should be tracked separately from the main production status.

For example, a job can be completed but unpaid.

### **12.3 Production start**

When an employee starts production, Doku records:

- Job number.
- Employee identity.
- Printer.
- Start time.
- Production settings.
- Production attempt number.

This provides an auditable record of the production attempt.

### **12.4 Production pause and resume**

An operator may pause production when:

- Paper runs out.
- Toner or ink is depleted.
- Printer error occurs.
- Customer requests a change.
- A document needs correction.
- A production interruption occurs.

The employee must record a reason when required by the business configuration.

### **12.5 Production exceptions**

Exceptions include:

- Paper jam.
- Printer malfunction.
- Incorrect print settings.
- Poor print quality.
- Damaged paper.
- Missing pages.
- Incorrect colour.
- Customer document problem.
- Operator error.
- Other production failure.

The system should record the problem, affected quantity, material loss where known and corrective action.

# **13. Material Consumption and Inventory Integration**

This is a critical design requirement.

Printing jobs consume physical resources, and those resources must be accounted for through the Inventory Centre.

### **13.1 Materials**

Examples include:

- A4 paper.
- A3 paper.
- Photo paper.
- Card stock.
- Toner.
- Ink.
- Binding covers.
- Binding combs.
- Laminating sheets.
- Other production supplies.

The business configures which materials are tracked in Doku Inventory.

### **13.2 Material estimation**

Before production, Doku may estimate material consumption based on:

- Page count.
- Number of copies.
- Paper size.
- Duplex settings.
- Colour requirements.
- Configured production rules.

These are estimates, not guaranteed measurements.

For example, toner consumption is difficult to determine accurately without suitable printer telemetry or a reliable business-specific estimation model.

### **13.3 Material consumption event**

Important proposed rule

**Creating a print job must not automatically deduct physical inventory.**

The system should separate:

1. Estimated material requirement.
2. Reserved material, if reservation is enabled.
3. Actual recorded consumption.
4. Wastage or damaged material.

A material consumption transaction should be recorded at an auditable production event.

For V1, the recommended approach is:

- At production start, optionally reserve tracked materials.
- During or after production, record actual usage.
- At the configured consumption point, post the inventory movement.
- Record wastage separately.
- If production fails, record consumed and wasted materials rather than simply reversing everything.

### **13.4 Example**

A job requires 100 A4 pages.

The system estimates 100 sheets.

During production:

- 95 sheets produce acceptable output.
- 3 sheets are damaged.
- 2 sheets are wasted during setup.

The recorded consumption is 100 sheets, with 5 sheets identified as wastage.

This provides better stock accuracy than recording only the number of successful pages.

### **13.5 Inventory movement records**

Every posted consumption transaction should contain:

- Job number.
- Material/product ID.
- Quantity consumed.
- Unit of measurement.
- Storage location.
- Production event.
- Employee.
- Date and time.
- Wastage quantity.
- Reason, if applicable.

The Inventory Centre remains the authoritative owner of stock records.

The Printing Centre requests and displays inventory information through approved APIs; it does not independently modify inventory database tables.

# **14. Quality Control**

[What are print layers? A guide to efficient print files](https://images.openai.com/static-rsc-4/DQQo6xaK8NHecsgeFzjR2jnY936vFGi-8FvyNdLDmm8Nufc13j-N8no3aUCDU6Mt4RhuEpvStip2SLAGNgkNEWpZ_wJOGhSIxBymBef63U9Re0o3C039cfOLlo3cGeFJHBp-g-SnRRtGB-93ujwSuI9NksdfdZDI5tCMT08VS7I?purpose=inline)

[blog.layerprep.com](https://blog.layerprep.com/blog/what-are-print-layers-guide-to-efficient-print-files?utm_source=chatgpt.com)

Quality Control ensures that completed production meets the customer's requirements.

### **14.1 Quality checklist**

The operator or authorised quality checker can inspect:

- Correct document.
- Correct page count.
- Correct quantity.
- Correct paper size.
- Correct orientation.
- Correct colour.
- Print clarity.
- Missing or duplicated pages.
- Paper damage.
- Finishing quality.

### **14.2 Quality results**

Each quality check can produce one of three outcomes:

- Passed.
- Failed.
- Passed with approved exception.

A failed job must include a reason.

### **14.3 Reprints**

Doku should support partial or complete reprints.

The reprint record should include:

- Original job reference.
- Reprint reference or attempt number.
- Reason.
- Affected quantity.
- Responsible employee.
- Additional material usage.
- Whether the reprint is chargeable.
- Customer approval, where required.

Reprints must not overwrite the original production history.

### **14.4 Reprint financial handling**

A reprint caused by a business production error should not automatically create a new customer charge.

A customer-requested change may create an additional quotation.

The business's authorised pricing and reprint policies determine the final treatment.

# **15. Completion, Payment and Collection**

[PrintSmith Vision Software Pricing, Alternatives & More 2026 | Capterra](https://images.openai.com/static-rsc-4/XgNmU8s7Oyt2HBcnDTMD_kkeRwtA9KaawI1RxNxa-O6eon4Jq0xOmGZ7BpBoIa4LDWH2BqOPxVsikplEWDVMyCglcbtKIVAHAios0eD3Gi68HrfZ8b6N7ADHgURPL5C0OzBFpcunL8XA386RdpgXysJAV_gj6XS9GDyjUqJsaXQ?purpose=inline)

[capterra.com](https://www.capterra.com/p/210917/ePs-PrintSmith-Vision/?utm_source=chatgpt.com)

Once production passes quality checks, the job moves to Completed.

### **15.1 Completion screen**

The completion screen displays:

- Job number.
- Customer.
- Job description.
- Completed quantity.
- Production completion time.
- Quality result.
- Quotation amount.
- Amount paid.
- Outstanding balance.
- Collection status.

### **15.2 Payment integration**

The Printing Centre should not build a separate payment ledger.

It should use the existing Doku POS and Finance services.

Payment methods may include configured methods such as:

- Cash.
- Customer account.
- Bank transfer recorded by an authorised employee.
- Other payment methods supported by the business.

Availability of electronic payment integrations must be verified independently rather than assumed.

### **15.3 Payment rules**

The system should support:

- Full payment.
- Partial payment.
- Outstanding balances.
- Customer account payments.
- Approved credit arrangements.
- Refunds where authorised.

Financial transactions must be recorded through authoritative backend services.

### **15.4 Collection**

The job can be marked as collected once it has been handed to the customer.

The collection record should include:

- Job number.
- Collection date and time.
- Employee responsible.
- Customer or authorised recipient.
- Collection confirmation method.

### **15.5 Receipts**

Doku should generate receipts containing:

- Business name.
- Business contact details.
- Receipt number.
- Job number.
- Customer information, where appropriate.
- Services supplied.
- Amount paid.
- Outstanding balance, if any.
- Payment method.
- Date and time.

Receipt printing should reuse Doku's shared receipt-generation infrastructure where available.

# **16. Scanning Centre**

The Scanning Centre is a specialised workspace within the Printing Centre.

Its purpose is to manage physical document scanning and conversion into digital files.

[Office Scanning Made Easy with Canon’s New Powerhouse Scanner | Canon U.S.A., Inc.](https://images.openai.com/static-rsc-4/IrzzYHN06QP25Pr_jF6c1nFRDONDjH4k8AuI8BzYqrtk_r9izKoDcSvDYe652F4wQ3iYx4ZKayk7j6Xf14HMNiKAMr9tL0aXBEJzxTIcrKfl0mABqPxZE9RNgrW3Z8FVA-z0wzIC3NRtIvZrKvTn62lIUNwE4a4acQOQLRhS8Ww?purpose=inline)

[usa.canon.com](https://www.usa.canon.com/newsroom/2023/20231025-scanner?utm_source=chatgpt.com)

### **16.1 V1 scanning workflow**

1. Select or register customer.
2. Select scanner or import an already scanned file.
3. Configure scan settings.
4. Scan document.
5. Review scanned pages.
6. Save the resulting file.
7. Optionally run OCR.
8. Classify the document.
9. Confirm filename and storage location.
10. Complete the scanning job.

### **16.2 Scanning options**

Depending on the connected device and its supported driver:

- Resolution.
- Colour or monochrome.
- Page size.
- Single-sided or duplex.
- File format.
- Multi-page scanning.

Doku must expose only settings supported by the selected scanning interface.

### **16.3 OCR**

Optical Character Recognition converts text in scanned images into searchable text.

V1 may support:

- OCR on scanned PDFs.
- Text extraction from images.
- Searchable PDF generation, where supported.
- Basic document classification.
- Manual correction and review.

OCR results must be treated as machine-generated text that may contain errors.

### **16.4 Document classification**

Doku may suggest categories such as:

- Letter.
- Application.
- Certificate.
- Invoice.
- Receipt.
- Form.
- Report.
- Other document.

The employee must be able to correct the suggested classification.

Doku should not assume that a document's category or legal significance is correct merely because AI identified it.

### **16.5 File naming**

Doku may suggest filenames based on document content.

For example:

`Customer_Application_2026-11-15.pdf`

However, the system must not silently rename, move or delete customer files.

The employee reviews and confirms the final filename and destination.

### **16.6 OCR privacy**

OCR can run locally where an appropriate engine is available.

If an external AI or OCR provider is used, the data transfer must follow Doku's Privacy Gateway and customer-data permission rules.

# **17. Doku Printing Assistant**

The Printing Centre integrates with Doku's broader intelligence infrastructure.

The assistant should support employees without taking control away from them.

### **17.1 V1 assistant capabilities**

The Printing Assistant may:

- Explain print settings.
- Identify possible document problems.
- Suggest suitable paper sizes.
- Estimate production time.
- Explain quotation calculations.
- Identify jobs approaching deadlines.
- Summarise production workload.
- Suggest queue priorities.
- Explain production exceptions.
- Recommend materials that may need replenishment.

### **17.2 Example interactions**

**Employee:**

"Show me all jobs that must be completed today."

**Doku:**

Displays jobs with deadlines today.

**Employee:**

"Which jobs are waiting for customer approval?"

**Doku:**

Displays the approval queue.

**Employee:**

"Why is this job more expensive than the previous one?"

**Doku:**

Explains the differences in page count, colour, paper, finishing and pricing rules.

**Employee:**

"Estimate the materials required for this job."

**Doku:**

Calculates an estimate using configured production rules and current inventory information.

### **17.3 Authority limitations**

The assistant may recommend actions but must respect employee authority.

It cannot independently:

- Approve its own financial adjustments.
- Override authorised pricing.
- Change stock records without a permitted workflow.
- Mark a job collected without a valid collection action.
- Delete customer files.
- Change business pricing rules without authority.

# **18. Job Details Workspace**

Every print job should have a dedicated details workspace.

[The flexible solution for your print shop | AccurioPro Flux](https://images.openai.com/static-rsc-4/2zHN0lnt9TQ7CY91gMLdU7Ha1XRiMF0x26StGZlM9sHdyO_Jii9EP8-oje4tH6Zjgr8XKOef8jgsF7AB8Q-l9cfRPJVY2POtEh-GadhYNUyf6632W7SsjMqdAv6eWUkVZJ42L-mpTs9LGxv8UNGhw28XXPAENOHyYWYXzPwH6o4?purpose=inline)

[accuriopro-flux.com](https://www.accuriopro-flux.com/?utm_source=chatgpt.com)

### **18.1 Proposed tabs**

| Tab             | Contents                                  |
| --------------- | ----------------------------------------- |
| Overview        | Customer, job summary and current status  |
| Files           | Submitted documents and previews          |
| Specifications  | Paper, colour, copies and finishing       |
| Quotation       | Pricing and approval history              |
| Production      | Assignments and production attempts       |
| Materials       | Estimated and actual material consumption |
| Quality Control | Inspection results and reprints           |
| Payments        | Payments and outstanding balances         |
| Collection      | Collection details                        |
| Activity        | Complete job activity timeline            |

### **18.2 Activity timeline**

The timeline should display important events:

- Job registered.
- Customer information updated.
- File uploaded.
- File inspected.
- Quotation created.
- Quotation approved.
- Production assigned.
- Production started.
- Production paused.
- Materials consumed.
- Quality check completed.
- Reprint requested.
- Payment recorded.
- Job collected.

Each event should record the relevant actor and timestamp.

Where applicable, events should reference the underlying transaction or approval record.

# **19. Roles and Permissions**

The Printing Centre uses Doku's central Identity and Authority services.

It must not invent an independent permissions system.

### **19.1 Proposed role responsibilities**

| Role                   | Responsibilities                                          |
| ---------------------- | --------------------------------------------------------- |
| Printing Manager       | Oversees printing operations and exceptions               |
| Front Counter Employee | Registers jobs, customers and quotations within authority |
| Printing Operator      | Produces jobs and records production activity             |
| Quality Checker        | Inspects output and records quality results               |
| Cashier                | Processes payments and receipts                           |
| Inventory Controller   | Manages materials and stock adjustments                   |
| Business Owner         | Configures pricing, policies and authority                |

These are suggested role templates, not fixed mandatory roles.

One employee may hold several roles.

### **19.2 Permission matrix**

| Action                      | Counter      | Operator | Manager  | Owner |
| --------------------------- | ------------ | -------- | -------- | ----- |
| Create print job            | Yes          | Optional | Yes      | Yes   |
| Upload files                | Yes          | Yes      | Yes      | Yes   |
| Inspect files               | Yes          | Yes      | Yes      | Yes   |
| Create quotation            | Limited      | No       | Yes      | Yes   |
| Approve discounts           | Limited      | No       | Yes      | Yes   |
| Assign production           | No           | Limited  | Yes      | Yes   |
| Start production            | No           | Yes      | Yes      | Yes   |
| Record material usage       | No           | Yes      | Yes      | Yes   |
| Complete quality check      | Optional     | Yes      | Yes      | Yes   |
| Approve reprint exceptions  | No           | No       | Yes      | Yes   |
| Process payments            | Configurable | No       | Optional | Yes   |
| Change pricing rules        | No           | No       | Limited  | Yes   |
| Configure printing services | No           | No       | Limited  | Yes   |

Actual permissions should be configurable using the central Authority Service.

The UI must hide or disable unavailable actions, but backend authorisation remains mandatory.

# **20. Integration with Other Doku Centres**

The Printing Centre is not an isolated component.

It must integrate with other business functions through formal service APIs and events.

### **20.1 Inventory Centre**

Responsibilities:

- Retrieve available materials.
- Estimate required materials.
- Reserve materials when enabled.
- Record consumption.
- Record wastage.
- Identify reorder requirements.

Inventory remains the authoritative source for stock quantities and movements.

### **20.2 POS Terminal**

Responsibilities:

- Retrieve completed printing jobs requiring payment.
- Create payment transactions.
- Generate receipts.
- Support customer account payments.
- Link transactions to print job references.

The POS remains the authoritative sales and payment interface.

### **20.3 Finance Centre**

Responsibilities:

- Receive financial transaction events.
- Record revenue through authorised financial workflows.
- Track customer balances.
- Support financial reporting.
- Link expenses and production costs.

The Printing Centre must not directly create or edit accounting ledger entries.

### **20.4 Customer Centre**

Responsibilities:

- Retrieve customer profiles.
- Register new customers.
- Display customer printing history.
- Track customer communication and preferences.
- Link quotations and jobs to customer records.

The Customer Centre remains the authoritative owner of customer records.

### **20.5 Command Centre**

The Printing Centre contributes relevant operational information to the Command Centre, including:

- Jobs received.
- Jobs in production.
- Jobs awaiting approval.
- Overdue jobs.
- Completed jobs.
- Printing revenue indicators.
- Material warnings.
- Equipment alerts.

The Command Centre receives summary information through approved interfaces, not direct database access.

### **20.6 Business Intelligence Centre**

Printing activity can contribute to reports on:

- Daily printing revenue.
- Job volumes.
- Average job completion time.
- Reprint rates.
- Material consumption.
- Service profitability.
- Customer activity.
- Equipment utilisation, where reliable data exists.

BI must distinguish actual measurements from estimated costs or production figures.

# **21. Proposed API Architecture**

The Printing Centre should operate through Django REST Framework APIs.

The following are proposed endpoint names, not existing implemented endpoints.

### **21.1 Print jobs**

```
GET     /api/v1/printing/jobs/
POST    /api/v1/printing/jobs/
GET     /api/v1/printing/jobs/{job_id}/
PATCH   /api/v1/printing/jobs/{job_id}/
POST    /api/v1/printing/jobs/{job_id}/cancel/
```

### **21.2 Files and inspection**

```
POST    /api/v1/printing/jobs/{job_id}/files/
GET     /api/v1/printing/jobs/{job_id}/files/
GET     /api/v1/printing/files/{file_id}/
POST    /api/v1/printing/files/{file_id}/inspect/
GET     /api/v1/printing/files/{file_id}/inspection/
GET     /api/v1/printing/files/{file_id}/preview/
```

File inspection should be handled by a managed background worker where necessary.

### **21.3 Quotations and approval**

```
POST    /api/v1/printing/jobs/{job_id}/quotations/
GET     /api/v1/printing/jobs/{job_id}/quotations/
POST    /api/v1/printing/quotations/{quotation_id}/issue/
POST    /api/v1/printing/quotations/{quotation_id}/approve/
POST    /api/v1/printing/quotations/{quotation_id}/reject/
POST    /api/v1/printing/quotations/{quotation_id}/revise/
```

### **21.4 Production**

```
GET     /api/v1/printing/production/queue/
POST    /api/v1/printing/jobs/{job_id}/assign/
POST    /api/v1/printing/jobs/{job_id}/start/
POST    /api/v1/printing/jobs/{job_id}/pause/
POST    /api/v1/printing/jobs/{job_id}/resume/
POST    /api/v1/printing/jobs/{job_id}/complete/
POST    /api/v1/printing/jobs/{job_id}/exceptions/
```

### **21.5 Materials and quality**

```
GET     /api/v1/printing/jobs/{job_id}/materials/
POST    /api/v1/printing/jobs/{job_id}/materials/estimate/
POST    /api/v1/printing/jobs/{job_id}/materials/consume/
POST    /api/v1/printing/jobs/{job_id}/materials/wastage/

POST    /api/v1/printing/jobs/{job_id}/quality-check/
POST    /api/v1/printing/jobs/{job_id}/reprints/
```

### **21.6 Printers and scanning**

```
GET     /api/v1/printing/printers/
POST    /api/v1/printing/printers/
GET     /api/v1/printing/printers/{printer_id}/
PATCH   /api/v1/printing/printers/{printer_id}/

POST    /api/v1/printing/scans/
GET     /api/v1/printing/scans/{scan_id}/
POST    /api/v1/printing/scans/{scan_id}/ocr/
```

### **21.7 Payment and collection**

```
POST    /api/v1/printing/jobs/{job_id}/payment-links/
GET     /api/v1/printing/jobs/{job_id}/payment-status/
POST    /api/v1/printing/jobs/{job_id}/collection/
```

Payment links are references to authoritative POS/Finance transactions. They must not create a second independent payment ledger.

### **21.8 API requirements**

All state-changing operations must support:

- Authentication.
- Authorisation.
- Input validation.
- Business-rule validation.
- Audit records.
- Idempotency where duplicate requests could create duplicate transactions.
- Consistent error responses.
- Transactional integrity.

# **22. KivyMD UI Component Architecture**

The Printing Centre should follow the existing Doku V1 desktop application architecture.

The desktop UI communicates with the Django backend through approved API clients.

It must not access business database tables directly.

### **22.1 Proposed package structure**

```
doku/
└── components/
    └── printing_centre/
        ├── __init__.py
        ├── manifest.json
        │
        ├── component.py
        ├── routes.py
        ├── permissions.py
        │
        ├── screens/
        │   ├── printing_overview.py
        │   ├── print_jobs.py
        │   ├── new_print_job.py
        │   ├── production_queue.py
        │   ├── quotations.py
        │   ├── quality_control.py
        │   ├── scanning_centre.py
        │   ├── printer_management.py
        │   └── printing_reports.py
        │
        ├── widgets/
        │   ├── job_card.py
        │   ├── job_table.py
        │   ├── job_status_badge.py
        │   ├── production_board.py
        │   ├── document_preview.py
        │   ├── file_upload_panel.py
        │   ├── quotation_summary.py
        │   ├── printer_selector.py
        │   ├── material_usage_panel.py
        │   ├── quality_checklist.py
        │   └── job_timeline.py
        │
        ├── forms/
        │   ├── job_intake_form.py
        │   ├── customer_form.py
        │   ├── production_settings_form.py
        │   ├── quotation_form.py
        │   └── exception_form.py
        │
        ├── services/
        │   ├── printing_api.py
        │   ├── document_service.py
        │   ├── inspection_service.py
        │   ├── printer_service.py
        │   ├── scanning_service.py
        │   └── quotation_service.py
        │
        ├── models/
        │   ├── job_view_model.py
        │   ├── quotation_view_model.py
        │   └── production_view_model.py
        │
        ├── state/
        │   ├── printing_state.py
        │   └── production_state.py
        │
        ├── assets/
        │   ├── icons/
        │   └── images/
        │
        └── tests/
            ├── test_job_intake.py
            ├── test_job_workflow.py
            ├── test_quotation_ui.py
            └── test_permissions_ui.py
```

This structure is a proposed component organisation. It must be reconciled with the established Doku V1 project structure before implementation.

### **22.2 UI implementation rules**

- Use shared Doku design-system components.
- Avoid duplicating common customer, payment and inventory widgets.
- Keep screen classes focused on presentation and interaction.
- Use service/API classes for backend communication.
- Keep business calculations on the backend.
- Use asynchronous operations for file inspection and other lengthy tasks.
- Display loading, error, offline and retry states.
- Preserve unsaved job-intake information when navigating between form stages where feasible.
- Ensure all important actions have visible confirmation and error handling.

### **22.3 Workspace integration**

The Printing Centre should support Doku's Workspace Manager.

For example, a printing employee could arrange:

- Production Queue on the main monitor.
- Document Preview on a second monitor.
- Job Details in a detachable panel.
- Doku Printing Assistant in a side workspace.

The Printing Centre must remain functional when used in a single-window layout.

# **23. Data and Business Integrity Rules**

The following rules are important to the reliability of the Printing Centre.

| Rule                 | Requirement                                         |
| -------------------- | --------------------------------------------------- |
| Job identity         | Every job has a unique backend-generated ID         |
| Job history          | Important state changes remain traceable            |
| File integrity       | Original customer files are preserved               |
| Quotation integrity  | Issued quotations retain their version history      |
| Approval integrity   | Customer and internal approvals are distinguishable |
| Production integrity | Every production attempt is recorded                |
| Inventory integrity  | Consumption is recorded through Inventory           |
| Payment integrity    | Payments are recorded through POS/Finance           |
| Collection integrity | Collection is recorded separately from completion   |
| Authority            | Backend enforces every protected action             |
| Offline operation    | Local operations have reliable persistence          |
| Duplicate prevention | Critical transactions support idempotency           |

### **23.1 Offline operation**

The initial Doku V1 installation should operate locally.

Internet access should not be required for ordinary local job registration, production management, quotations, inventory integration within the same local installation and payment recording through local Doku services.

However, certain external integrations may be unavailable offline.

The interface must clearly show whether a job is saved locally, synchronised or awaiting synchronisation when networked deployment is introduced.

### **23.2 Audit trail**

The system should record:

- Who created the job.
- Who changed its specifications.
- Who issued the quotation.
- Who recorded approval.
- Who started production.
- Who recorded material consumption.
- Who performed quality checks.
- Who processed payments.
- Who recorded collection.

Sensitive file access and administrative actions should follow the wider Doku privacy and audit policies.

# **24. V1 Implementation Scope**

The Printing Centre must deliver practical value without attempting to implement an industrial-scale print-management system in its first release.

### **24.1 V1 features**

Included in proposed V1

| Feature               | V1 scope                                           |
| --------------------- | -------------------------------------------------- |
| Printing Overview     | Basic operational dashboard                        |
| Job Management        | Create, edit, search and track jobs                |
| Customer Selection    | Existing and walk-in customers                     |
| File Handling         | Import and manage supported document files         |
| Document Inspection   | Basic metadata and page inspection                 |
| Document Preview      | Basic PDF/image preview                            |
| Production Settings   | Core paper, colour, copies and layout settings     |
| Quotations            | Configurable pricing and quotation generation      |
| Approval              | Manually recorded customer approval                |
| Production Queue      | List and basic board views                         |
| Production Tracking   | Start, pause, resume and complete                  |
| Printer Selection     | Registered printer selection                       |
| Printing              | Use supported operating-system printing interfaces |
| Quality Control       | Basic checklist and pass/fail                      |
| Reprints              | Record reprints and reasons                        |
| Materials             | Estimate and record tracked material consumption   |
| Inventory Integration | Consume stock through Inventory APIs               |
| Payment               | Link to POS payment workflows                      |
| Receipts              | Generate and print receipts                        |
| Collection            | Record customer collection                         |
| Scanning              | Basic supported scanner integration or file import |
| OCR                   | Basic local or approved OCR integration            |
| Audit                 | Record important job actions                       |

### **24.2 Deferred features**

Future releases

The following capabilities should be designed for but not required for V1:

- Advanced colour-management systems.
- Automated calibration.
- Professional prepress tools.
- Advanced PDF editing.
- Complex imposition and booklet layouts.
- Advanced variable-data printing.
- Automated print-cost measurement using device telemetry.
- Universal printer status monitoring.
- Printer fleet optimisation.
- Automated maintenance prediction.
- Advanced production scheduling.
- Sophisticated multi-machine job balancing.
- Customer online print portals.
- Remote customer file submission.
- Automated customer proofing portals.
- Advanced print production analytics.
- Industrial finishing-machine integrations.
- Advanced document recognition and classification.
- Multi-branch production routing.

These features can become part of the future Doku Business Services and Creative Studio ecosystem.

# **25. Acceptance Criteria**

The Printing Centre V1 is considered ready for release when the following requirements are satisfied.

### **25.1 Job management**

- Employees can register a new print job.
- Every job receives a unique reference.
- Employees can attach supported files.
- Jobs can be searched and filtered.
- Job history is preserved.
- Job states follow valid transitions.

### **25.2 Document inspection**

- Supported files can be validated.
- Basic document metadata can be extracted.
- Page count is available when supported.
- Document preview works for supported formats.
- Inspection failures are clearly reported.
- Original files remain preserved.

### **25.3 Quotations and approvals**

- Pricing uses configured business rules.
- Quotation calculations are performed by backend services.
- Quotations can be generated and issued.
- Customer approval can be recorded.
- Internal approvals are distinguished from customer approvals.
- Unauthorised discounts are rejected.

### **25.4 Production**

- Jobs can enter the production queue.
- Employees can assign operators and printers.
- Production can be started and paused.
- Production attempts are recorded.
- Production exceptions can be recorded.
- Completed jobs can undergo quality checks.
- Failed jobs can be sent for reprinting.

### **25.5 Inventory**

- Material estimates can be displayed.
- Actual material consumption can be recorded.
- Wastage can be recorded separately.
- Inventory movements are created through the Inventory service.
- Duplicate consumption requests are prevented.

### **25.6 Payment and collection**

- Completed jobs can be sent to POS for payment.
- Payment status is linked to authoritative transactions.
- Receipts can be generated.
- Outstanding balances are displayed correctly.
- Customer collection can be recorded.

### **25.7 Security and reliability**

- Backend permissions are enforced.
- File access is restricted.
- Critical actions are audited.
- Offline local workflows are tested.
- Failed API requests do not create duplicate transactions.
- Backup and recovery include required printing records and files.
- Unsupported printer features are not falsely presented as available.

# **26. Proposed Design Decisions Register**

The following decisions are proposed for the Printing Centre. They are not yet formally accepted.

| ID      | Proposed decision                                                                                            |
| ------- | ------------------------------------------------------------------------------------------------------------ |
| PRN-001 | Printing Centre is the central workspace for managed printing and scanning operations.                       |
| PRN-002 | Every managed printing request receives a unique backend-generated job reference.                            |
| PRN-003 | Print jobs follow a controlled lifecycle with traceable state transitions.                                   |
| PRN-004 | Customer files are stored and managed through Doku's approved file-handling architecture.                    |
| PRN-005 | Document inspection must distinguish detected, estimated and unavailable information.                        |
| PRN-006 | Quotations use backend-controlled pricing rules.                                                             |
| PRN-007 | Customer approval and internal business approval are separate records.                                       |
| PRN-008 | Production assignments and attempts are recorded in job history.                                             |
| PRN-009 | Creating a job does not automatically deduct physical inventory.                                             |
| PRN-010 | Actual material consumption is recorded through an auditable Inventory transaction.                          |
| PRN-011 | Reprints preserve the original production history.                                                           |
| PRN-012 | Payment and receipts use the shared POS and Finance services.                                                |
| PRN-013 | Job completion and customer collection are separate states.                                                  |
| PRN-014 | Scanning and OCR are integrated into the Printing Centre.                                                    |
| PRN-015 | Printer capabilities are determined from available drivers, integrations or authorised manual configuration. |
| PRN-016 | AI suggestions do not bypass customer, financial or operational authority.                                   |
| PRN-017 | Printing Centre operates through Django REST APIs rather than direct database access.                        |
| PRN-018 | V1 prioritises reliable local printing workflows over advanced print automation.                             |

# **27. Final Design Position**

The Doku Printing Centre should become a complete operational workspace for stationery and printing businesses.

Its most important achievement in V1 is not sophisticated artificial intelligence or complex printer automation.

It is the ability to manage the entire customer printing workflow reliably:

## **The Doku Printing Workflow**

**Customer Request**

Register customer and job

**Document Inspection**

Inspect files and requirements

**Quotation**

Calculate and obtain approval

**Production**

Assign, print and track

**Quality Control**

Inspect and approve output

**Payment and Collection**

Settle and deliver the job

**Connected Doku Business Records**

Inventory · POS · Finance · Customers · Reporting · Audit

The Printing Centre should ultimately make it possible for a small printing business to operate with the workflow discipline, recordkeeping and visibility of a much larger production organisation, without making the software unnecessarily difficult for employees.

**End of specification.**