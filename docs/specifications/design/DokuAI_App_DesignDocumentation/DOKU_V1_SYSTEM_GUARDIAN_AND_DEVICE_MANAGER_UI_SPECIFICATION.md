# **Doku V1 — System Guardian & Device Manager UI Specification**

**Filename:** `DOKU_V1_SYSTEM_GUARDIAN_AND_DEVICE_MANAGER_UI_SPECIFICATION.md`\
**Document status:** V1 UI specification\
**Product:** Doku\
**Developer:** DokuAI\
**Version:** 1.0

This specification defines the System Guardian as Doku's unified environment for managing the computer, files, storage, applications and connected devices.

It follows the established Doku V1 desktop UI shell, component architecture, design system, security model and workspace principles. It does not introduce a separate operating system or replace existing platform services.

## **1. Purpose and product definition**

### **1.1 Purpose**

System Guardian gives business owners and authorised employees a central place to understand, manage and maintain the computer environment on which Doku operates.

It combines traditional device-management functions with intelligent file organisation, system diagnostics and AI-assisted guidance.

The goal is to make routine computer management accessible to people who may not have technical knowledge, while still providing the controls required by IT administrators and advanced users.

### **1.2 Product definition**

System Guardian is Doku's device, file and system-management environment.

It provides:

- Computer and device health monitoring.
- File browsing and organisation.
- Intelligent file discovery and management.
- Storage analysis and cleanup assistance.
- Duplicate-file detection.
- USB and external-device management.
- Printer and scanner management.
- Installed application management.
- System diagnostics and performance monitoring.
- Security coordination with Doku Security Centre.
- Device activity and administrative records.
- Conversational assistance for file and device tasks.

### **1.3 Product boundary**

System Guardian and Security Centre have related but distinct responsibilities.

| Area                   | System Guardian                                  | Security Centre                              |
| ---------------------- | ------------------------------------------------ | -------------------------------------------- |
| Computer health        | Primary responsibility                           | Receives relevant security indicators        |
| File management        | Primary responsibility                           | Security scanning and threat response        |
| Storage management     | Primary responsibility                           | Security-related storage alerts              |
| USB devices            | Device access and file operations                | Security assessment and threat handling      |
| Printers and scanners  | Device configuration and operation               | Security-related monitoring                  |
| Application management | Installed applications and integrity information | Security policies and threat response        |
| Malware                | Coordinates with approved protection providers   | Security incidents, containment and response |
| Audit records          | Device and file activity                         | Security events and investigations           |

System Guardian must not attempt to become a replacement antivirus product. It integrates with established protection providers and coordinates with Security Centre.

## **2. Design principles**

The following principles govern the System Guardian interface.

1. **Clarity:** Users should understand the state of their computer without technical expertise.
2. **Control:** Users retain authority over file operations and device changes.
3. **Safety:** Destructive or consequential operations require confirmation.
4. **Transparency:** Doku explains what it intends to change and why.
5. **Reversibility:** Supported file operations should provide recovery or undo options.
6. **Separation of duties:** Ordinary employees cannot perform administrator-only operations.
7. **Intelligence with restraint:** AI recommends and assists but does not silently modify files or system settings.
8. **Integration:** System Guardian uses established Doku services rather than creating duplicate platform infrastructure.
9. **Progressive complexity:** Basic users see straightforward controls; authorised advanced users can access detailed information.
10. **Offline resilience:** Core local device and file-management functions remain available without an internet connection.

## **3. Position within the Doku interface**

System Guardian is a specialised Doku workspace, accessible from the global navigation panel.

\
DOKU DESKTOP ENVIRONMENT\
│\
├── Global Navigation Panel\
│\
├── Command Bar\
│\
├── Main Workspace\
│   └── System Guardian\
│       ├── Overview\
│       ├── File Explorer\
│       ├── File Intelligence\
│       ├── Storage Manager\
│       ├── Duplicate Detection\
│       ├── External Devices\
│       ├── Printers & Scanners\
│       ├── Applications\
│       ├── System Monitor\
│       ├── Diagnostics\
│       └── Activity & History\
│\
├── Notification & Activity Centre\
│\
└── Doku Intelligence Assistant\


System Guardian follows the global Doku workspace rules:

- Components can be docked, floated, detached and resized.
- Components can be moved between monitors.
- Users can save workspace arrangements.
- Workspaces can be restored subject to available devices and permissions.
- System Guardian components can participate in approved Workspace Context System interactions.

## **4. System Guardian navigation structure**

The workspace navigation is organised into functional groups.

| Group    | Navigation item     | Purpose                                       |
| -------- | ------------------- | --------------------------------------------- |
| Overview | Guardian Dashboard  | Overall system and device status              |
| Files    | File Explorer       | Browse and manage files                       |
| Files    | File Intelligence   | AI-assisted organisation and discovery        |
| Storage  | Storage Manager     | Disk capacity and storage analysis            |
| Storage  | Duplicate Detection | Find duplicate files                          |
| Devices  | External Devices    | USB and external storage                      |
| Devices  | Printers & Scanners | Manage printing and scanning hardware         |
| Software | Applications        | Installed applications and updates            |
| System   | System Monitor      | Resource and performance information          |
| System   | Diagnostics         | Troubleshooting and health checks             |
| Records  | Activity & History  | Review significant device and file operations |

Navigation items are displayed according to the user's role and permissions.

# **5. Guardian Dashboard**

## **5.1 Purpose**

The Guardian Dashboard provides a single overview of the computer environment.

It should answer:

- Is this computer functioning normally?
- Are there device problems?
- Is storage running low?
- Are connected devices available?
- Are applications or system components reporting problems?
- Are there operations requiring attention?

## **5.2 Dashboard layout**

\
┌────────────────────────────────────────────────────────────────────┐\
│ SYSTEM GUARDIAN                                  [Computer Context] │\
│ Your computer and connected environment                            │\
├────────────────────────────────────────────────────────────────────┤\
│                                                                    │\
│ SYSTEM HEALTH                                                      │\
│ [Overall Status] [Storage] [Memory] [CPU] [Device Status]          │\
│                                                                    │\
├────────────────────────────────────────────────────────────────────┤\
│                                                                    │\
│ SYSTEM ATTENTION                 CONNECTED DEVICES                  │\
│ • Low storage warning           • Printer                         │\
│ • Application update available  • Scanner                         │\
│ • No critical device errors     • External drive                  │\
│                                                                    │\
├────────────────────────────────────────────────────────────────────┤\
│                                                                    │\
│ STORAGE OVERVIEW                 SYSTEM ACTIVITY                   │\
│ [Drive Usage]                    • Recent file operation           │\
│ [Category Breakdown]             • USB device connected            │\
│                                  • Printer status changed          │\
│                                                                    │\
├────────────────────────────────────────────────────────────────────┤\
│                                                                    │\
│ DOKU GUARDIAN INTELLIGENCE                                         │\
│ "Your main drive is approaching its configured warning level."    │\
│ [Review Storage] [Ask Doku]                                        │\
│                                                                    │\
└────────────────────────────────────────────────────────────────────┘\


## **5.3 Dashboard regions**

### **A. System Health**

Displays:

- Overall system status.
- CPU utilisation.
- Memory utilisation.
- Storage status.
- Available disk capacity.
- System uptime.
- Device health indicators.
- Pending maintenance recommendations.

The overall status is a summary, not a guarantee that the computer is free of problems.

### **B. System Attention**

Shows conditions requiring attention:

- Low disk space.
- Device disconnection.
- Printer or scanner errors.
- Failed backup notifications.
- Application update availability.
- System service failures.
- Unresolved diagnostic warnings.

Each item links to the relevant management screen.

### **C. Connected Devices**

Displays recognised connected hardware:

- Printers.
- Scanners.
- USB storage.
- External drives.
- Other supported peripherals.

Each device shows its name, connection status and relevant actions.

### **D. Storage Overview**

Shows available storage devices and usage.

Users can open Storage Manager directly from this panel.

### **E. System Activity**

Shows recent significant actions, such as:

- Files moved or renamed.
- External drives connected or removed.
- Printers installed or disconnected.
- Applications updated.
- Storage cleanup operations.
- Diagnostic tasks completed.

### **F. Guardian Intelligence**

Provides concise, evidence-based recommendations.

Examples:

- "Your main drive has limited remaining space."
- "Three files appear to be duplicates. Review them before deciding whether to remove anything."
- "Your printer is connected but currently unavailable."
- "A recent diagnostic check found a problem with a device driver."

Recommendations must identify the source of their information and distinguish confirmed conditions from estimates.

# **6. File Explorer**

## **6.1 Purpose**

File Explorer provides a unified file-management interface inside Doku.

It should allow users to work with files without leaving the Doku environment for ordinary file operations.

It does not replace the operating system's file manager in every situation. Some system-level locations and operations may require native operating-system interfaces.

## **6.2 File Explorer layout**

\
┌────────────────────────────────────────────────────────────────────┐\
│ FILE EXPLORER                                                       │\
├──────────────────┬─────────────────────────────────────────────────┤\
│ LOCATIONS        │ Search files and folders...                     │\
│                  ├─────────────────────────────────────────────────┤\
│ Home             │ Name        Type       Size       Modified       │\
│ Desktop          │                                               │\
│ Documents        │ Business    Folder     —          Today          │\
│ Downloads        │ Invoices    Folder     —          Yesterday      │\
│ Pictures         │ Report.pdf  PDF        2.4 MB     Today          │\
│ Videos           │ Logo.png    Image      850 KB     Monday         │\
│ Music            │                                               │\
│                  │                                               │\
│ This Computer    │                                               │\
│ Local Disk (C:)  │                                               │\
│ External Drives  │                                               │\
│ Network Locations│                                               │\
├──────────────────┴─────────────────────────────────────────────────┤\
│ Selected: Report.pdf     [Open] [Preview] [Rename] [Move] [More]    │\
└────────────────────────────────────────────────────────────────────┘\


## **6.3 Navigation panel**

The navigation panel contains:

- Home.
- Desktop.
- Documents.
- Downloads.
- Pictures.
- Videos.
- Music.
- This Computer.
- Local drives.
- External drives.
- Network locations, where supported.
- Pinned folders.
- Recent files.

Users can pin frequently used locations.

Access to restricted folders must follow operating-system permissions and Doku's own security policies.

## **6.4 File listing**

Supported views:

- Details view.
- List view.
- Grid view.
- Large icon view.
- Preview-oriented view.

Available file information:

- Name.
- File type.
- File size.
- Date created, where available.
- Date modified.
- File location.
- File owner or access information, where available.
- Synchronisation status, where applicable.

## **6.5 File operations**

Supported operations include:

- Open.
- Preview.
- Copy.
- Cut.
- Paste.
- Move.
- Rename.
- Create folder.
- Delete.
- Restore from supported recovery.
- Compress.
- Extract.
- Share through approved Doku sharing mechanisms.
- Copy file path.
- View properties.

Operations must respect the operating system's file permissions.

### **Safety requirements**

- Delete operations require appropriate confirmation.
- Permanent deletion must be clearly distinguished from ordinary deletion.
- Bulk operations show the number of affected files.
- Moving files across storage devices must communicate that the operation may take time.
- Failed operations must report which files succeeded and which failed.
- File operations must not silently overwrite existing files.
- Where possible, users should be able to undo recent supported operations.

# **7. File Preview and Inspection**

## **7.1 Purpose**

File Preview allows users to inspect documents and media before opening them in another application.

Supported preview formats depend on installed libraries and available viewers.

Potential formats:

- PDF.
- TXT.
- CSV.
- DOCX.
- XLSX.
- PPTX.
- PNG.
- JPG.
- JPEG.
- WebP.
- Common audio formats.
- Common video formats.

Unsupported files should display a clear message with an option to open them using an installed compatible application.

## **7.2 Preview interface**

The preview panel should contain:

- File name.
- File type.
- File size.
- Location.
- Preview content.
- File properties.
- Open with application.
- Print.
- Share, subject to permissions.

For supported documents, the preview can show:

- Page count.
- Page navigation.
- Zoom.
- Orientation.
- Document metadata.

The previewer must treat files as untrusted input. It must not execute embedded scripts or macros merely because a user previews a file.

## **7.3 File inspection**

Doku may analyse supported files to identify:

- File format.
- Page count.
- Image dimensions.
- File size.
- Document metadata.
- Potentially corrupted files.
- Unsupported formats.
- Password protection.
- Potentially suspicious file characteristics.

File inspection is not equivalent to a malware scan. Security assessment remains the responsibility of the Security Centre and approved protection providers.

# **8. File Intelligence**

## **8.1 Purpose**

File Intelligence provides AI-assisted file discovery, classification and organisation.

It is one of the most important intelligent capabilities of System Guardian.

Users should be able to ask Doku questions in natural language instead of manually navigating complex folder structures.

## **8.2 Main capabilities**

### **A. Intelligent File Discovery**

Users can search using descriptions rather than exact filenames.

Examples:

- "Find the invoice I received last month."
- "Show me all printing job documents."
- "Find the latest version of my business proposal."
- "Show documents related to my stationery suppliers."
- "Find all PDF files in the Downloads folder."

Results should explain why each file matched.

### **B. File Classification**

Doku can suggest categories based on:

- File extension.
- Document content, where permitted.
- Filename.
- Metadata.
- Folder location.
- User-defined business categories.

Example categories:

- Business documents.
- Customer records.
- Supplier documents.
- Financial records.
- Printing jobs.
- Marketing materials.
- Images and graphics.
- Personal documents.
- Archived records.

Classification is advisory unless the user explicitly approves an automatic rule.

### **C. Intelligent Renaming**

Doku can propose more meaningful filenames.

Example:

\
Before:\
IMG_20261115_001.jpg\
\
Suggested:\
2026-11-15_Customer-Receipt.jpg\


The interface must show:

- Original filename.
- Suggested filename.
- Reason for suggestion.
- Target folder, if relevant.
- Potential filename conflicts.

Users must approve the change.

### **D. Folder Organisation**

Doku can recommend a folder structure.

Example:

\
Business Documents/\
│\
├── Customers/\
│   ├── Customer Records/\
│   └── Customer Orders/\
│\
├── Finance/\
│   ├── Invoices/\
│   ├── Receipts/\
│   └── Expenses/\
│\
├── Suppliers/\
│   ├── Quotations/\
│   └── Purchase Orders/\
│\
├── Printing Jobs/\
│   ├── Pending/\
│   ├── Completed/\
│   └── Archived/\
│\
└── Marketing/\
&#x20;   ├── Posters/\
&#x20;   ├── Logos/\
&#x20;   └── Advertisements/\


This is an example structure, not a mandatory directory layout.

### **E. Organisation Review**

Before applying changes, Doku displays a proposed action list.

| File             | Proposed action       | Destination        |
| ---------------- | --------------------- | ------------------ |
| invoice_001.pdf  | Rename                | Finance/Invoices   |
| scan_005.pdf     | Move                  | Supplier Documents |
| logo_final.png   | Keep                  | Marketing/Logos    |
| document_002.pdf | Review classification | Unchanged          |

Users can approve individual actions or approve the complete reviewed batch.

## **8.3 File Intelligence interface**

The interface contains:

1. Natural-language command area.
2. Search and discovery results.
3. Suggested categories.
4. Organisation recommendations.
5. Proposed actions.
6. Approval controls.
7. Action history.

### **Critical safety rule**

Doku must never silently move, rename or delete user files as a result of an AI recommendation.

The default workflow is:

**Analyse → Recommend → Preview → Approve → Execute → Verify → Record**

Users must be able to cancel before execution.

For supported operations, Doku should retain sufficient information to reverse the operation.

## **8.4 File Intelligence permissions**

File access is governed by:

- User identity.
- Organisation and branch context.
- Folder permissions.
- Data classification.
- File sensitivity.
- AI processing permissions.
- External processing consent.

Files must not be transmitted to external AI providers without an applicable permission and approved data-processing pathway.

# **9. Storage Manager**

## **9.1 Purpose**

Storage Manager helps users understand how their computer's storage is being used.

It provides capacity information and identifies potential storage problems.

## **9.2 Storage dashboard**

Displays:

- Available drives.
- Total capacity.
- Used capacity.
- Free capacity.
- Filesystem, where available.
- Drive type, where available.
- Health information, where supported.
- Storage warning status.

## **9.3 Storage visualisation**

\
LOCAL DISK (C:)\
\
Used:  380 GB\
Free:  120 GB\
Total: 500 GB\
\
[████████████████████░░░░░░]\
\
Storage categories:\
• Documents\
• Images\
• Videos\
• Applications\
• Downloads\
• Other files\


Category breakdowns may be estimates where file access is restricted or filesystem information is incomplete.

## **9.4 Storage analysis**

Users can inspect:

- Largest files.
- Largest folders.
- Old files.
- Temporary files.
- Downloads.
- Large media collections.
- Application storage.
- Doku data storage.
- Backup storage.

The interface must distinguish between files that are safe to review and files that should not be removed without technical understanding.

## **9.5 Cleanup recommendations**

Examples:

- Review large files.
- Review old downloads.
- Review duplicate files.
- Remove approved temporary files.
- Move archived material to external storage.

Doku must not recommend removing operating-system files or application dependencies without a verified safe procedure.

## **9.6 Cleanup workflow**

**Scan → Analyse → Select → Preview → Confirm → Execute → Verify**

Every cleanup operation should show:

- Files or categories affected.
- Estimated space to be recovered.
- Whether deletion is reversible.
- Any associated risk.
- Whether administrator permission is required.

# **10. Duplicate Detection**

## **10.1 Purpose**

Duplicate Detection identifies files that appear to contain identical or substantially similar content.

The objective is to reduce unnecessary storage usage without accidentally deleting important records.

## **10.2 Detection methods**

The system may use:

1. File size comparison.
2. Cryptographic hashes.
3. File metadata.
4. Image similarity analysis, where supported.
5. Document similarity analysis, where supported.

Exact duplicate detection should rely on robust content hashing rather than filenames alone.

Similar files must be clearly distinguished from exact duplicates.

## **10.3 Results interface**

\
DUPLICATE FILE REVIEW\
\
Group 1 — Exact duplicates\
\
[ ] invoice_copy.pdf\
&#x20;   Documents/Invoices/\
&#x20;   2.1 MB\
\
[ ] invoice_copy_2.pdf\
&#x20;   Downloads/\
&#x20;   2.1 MB\
\
Recommended action:\
Keep one verified copy and review the other.\
\
[Review] [Keep Both] [Select for Removal]\


## **10.4 Duplicate handling rules**

- Never automatically delete duplicates.
- Show all known locations.
- Identify the original or preferred copy only when evidence supports that recommendation.
- Preserve files with different business or legal significance.
- Warn when files are referenced by Doku records or business workflows.
- Provide a recovery option where supported.
- Record approved bulk removal operations.

A file that appears duplicated may still be required in different business contexts.

# **11. External Devices**

## **11.1 Purpose**

External Devices manages removable storage and supported peripherals connected to the computer.

It provides a consistent interface for identifying devices, reviewing their status and carrying out approved operations.

## **11.2 Supported device categories**

- USB flash drives.
- External hard drives.
- External solid-state drives.
- Memory cards and card readers.
- USB-connected printers.
- USB-connected scanners.
- Other supported peripherals.

Bluetooth and network-connected devices may be included when the operating system and available integration providers expose reliable device information.

## **11.3 Device overview**

Each device entry should show:

- Device name.
- Device category.
- Manufacturer and model, where available.
- Connection type.
- Connection status.
- Capacity, where applicable.
- Filesystem, where available.
- Assigned drive location.
- Last detected time.
- Security assessment status, when supplied by Security Centre.

## **11.4 USB connection workflow**

When removable storage is connected:

1. Detect the device through the operating system.
2. Identify the device and available metadata.
3. Apply the configured removable-device policy.
4. Request a security assessment through the approved protection integration.
5. Present the device status to the user.
6. Allow permitted operations.

The system must not automatically execute programs or scripts from removable storage.

Autorun and automatic execution of untrusted content must be disabled or blocked through supported operating-system controls.

## **11.5 Device detail screen**

\
┌─────────────────────────────────────────────────────────────┐\
│ EXTERNAL DEVICE                                              │\
├─────────────────────────────────────────────────────────────┤\
│ USB Storage Device                                           │\
│                                                             │\
│ Status: Connected                                           │\
│ Capacity: 32 GB                                             │\
│ Available: 18 GB                                            │\
│ Filesystem: FAT32                                           │\
│                                                             │\
│ Security assessment: [Status from Security Centre]          │\
│                                                             │\
│ Available actions:                                          │\
│ [Browse Files] [Copy Files] [Print Files] [Properties]      │\
│ [Safely Remove]                                              │\
└─────────────────────────────────────────────────────────────┘\


## **11.6 Supported operations**

- Browse device contents.
- Copy files to the computer.
- Copy files to the device.
- Print supported files.
- Save approved business documents.
- View device properties.
- Review available storage.
- Safely remove the device.

Operations involving sensitive business records must respect the organisation's data-transfer policies.

## **11.7 Device restrictions**

Authorised administrators may configure:

- Whether removable storage is allowed.
- Whether read-only access is enforced.
- Whether file transfers require approval.
- Whether security scanning is required.
- Which user roles may access external devices.
- Whether specific device classes are restricted.

A device restriction must not be silently bypassed by an ordinary employee.

## **11.8 Safe removal**

The Safe Removal action must:

1. Check whether the device is busy.
2. Identify files or operations still in progress.
3. Ask the user to close or complete relevant operations.
4. Request operating-system safe-eject handling.
5. Confirm successful removal or report the reason it failed.

Doku must never display a successful-ejection message unless the operating system confirms the operation.

# **12. Printers & Scanners**

## **12.1 Purpose**

This section manages the hardware devices used by Doku's business workflows.

It provides visibility into connected printers and scanners and supports common configuration and troubleshooting operations.

Printing Centre remains responsible for print-job intake, production workflows, quotations and customer-facing printing operations.

System Guardian manages the underlying device environment.

## **12.2 Device overview**

The interface displays:

- Installed printers.
- Installed scanners.
- Default printer.
- Connection type.
- Device status.
- Availability.
- Queue status, where accessible.
- Manufacturer and model.
- Driver information.
- Last detected time.

## **12.3 Printer management**

Supported actions, subject to operating-system and driver capabilities:

- View printer status.
- Set default printer.
- Open printer properties.
- View print queue.
- Pause or resume a queue.
- Cancel authorised print jobs.
- Run a test page.
- View installed driver information.
- Identify connection problems.
- Open supported system configuration screens.

System Guardian must not bypass print permissions or interfere with jobs belonging to other users without appropriate authority.

## **12.4 Scanner management**

Supported capabilities:

- Detect installed scanners.
- Display scanner status.
- Select a scanner.
- Review available scan profiles.
- Open scanner configuration.
- Run a test scan.
- Identify connectivity problems.
- Open Printing Centre's scan workflow.

Scanner-specific capabilities depend on the installed driver and supported operating-system interfaces.

## **12.5 Device troubleshooting**

Example:

\
PRINTER DIAGNOSTICS\
\
Device: Office Printer\
Status: Unavailable\
\
Checks:\
✓ Printer detected\
✓ Driver installed\
✗ Connection not responding\
✓ No known Doku configuration error\
\
Suggested next steps:\
1\. Check power and connection.\
2\. Verify network or USB connectivity.\
3\. Recheck printer availability.\
\
[Run Checks Again] [View Troubleshooting Guide]\


Doku should distinguish between:

- Hardware problems.
- Connection problems.
- Driver problems.
- Operating-system print-service problems.
- Doku application configuration problems.

It must not claim to have repaired a device unless the relevant operation has actually succeeded.

# **13. Application Manager**

## **13.1 Purpose**

Application Manager provides visibility into installed applications and supported application-maintenance operations.

It helps authorised users understand what software is installed and whether any application requires attention.

## **13.2 Application overview**

Each application entry may show:

- Application name.
- Publisher.
- Installed version.
- Installation date, where available.
- Installation location.
- Update status, where supported.
- Application status.
- Source or installation provider, where known.

## **13.3 Application detail screen**

The detail screen contains:

- Application information.
- Version information.
- Publisher information.
- Installation details.
- Available updates.
- Compatibility information, where available.
- Related diagnostic records.
- Available maintenance actions.

## **13.4 Supported actions**

Depending on the operating system and application installation method:

- Open application.
- View details.
- Check for updates.
- Open official update mechanism.
- Review application permissions, where supported.
- Repair installation, where supported.
- Uninstall through the approved system mechanism.
- Review application-related diagnostics.

Uninstalling business-critical applications requires appropriate authority and confirmation.

## **13.5 Doku component management**

Doku-installed components must be managed through the existing Doku Component Runtime and Deployment Service.

System Guardian may display:

- Installed Doku components.
- Component version.
- Component publisher.
- Signature status.
- Runtime status.
- Update availability.
- Installation health.
- Compatibility warnings.

It must not implement a second component installation or update system.

Third-party components remain subject to the established Doku security, signing, isolation and deployment policies.

# **14. System Monitor**

## **14.1 Purpose**

System Monitor provides real-time and historical information about the computer's resource usage and operational condition.

It is intended for everyday users and authorised technical personnel.

## **14.2 Monitoring categories**

### **A. Processor**

Displays:

- CPU utilisation.
- Processor identification, where available.
- Logical processor count.
- Historical utilisation.
- Significant utilisation spikes.

### **B. Memory**

Displays:

- Total memory.
- Used memory.
- Available memory.
- Memory utilisation.
- Processes with unusually high memory consumption, where permitted.

### **C. Storage activity**

Displays:

- Drive utilisation.
- Read/write activity.
- Available capacity.
- Storage response information, where supported.
- Potentially unusual activity patterns.

### **D. Network**

Displays:

- Connection status.
- Network interface.
- Transfer rates.
- Current connectivity.
- Connection diagnostics.

Network monitoring must not become covert employee internet surveillance.

### **E. Processes and services**

Authorised users may inspect:

- Running processes.
- Process names.
- Resource consumption.
- Application associations.
- Service status.
- Startup entries, where supported.

Ending a process or stopping a service must require suitable permissions and appropriate warnings.

System-critical services must be protected against casual termination.

## **14.3 Monitoring views**

- Live Overview.
- CPU & Memory.
- Storage Activity.
- Network Activity.
- Processes.
- Services.
- Historical Performance.

## **14.4 Resource history**

Where local retention is enabled, System Monitor can show:

- CPU trends.
- Memory trends.
- Storage capacity trends.
- Network activity trends.
- Significant system events.

Retention periods should be configurable, subject to storage and privacy policies.

# **15. Diagnostics & Troubleshooting**

## **15.1 Purpose**

Diagnostics helps users identify and resolve common problems with the computer and connected hardware.

It should translate technical findings into understandable explanations and actionable guidance.

## **15.2 Diagnostic categories**

- Computer health.
- Storage health and capacity.
- Printer connectivity.
- Scanner connectivity.
- USB device detection.
- Network connectivity.
- Application availability.
- Doku runtime health.
- Doku local backend health.
- Synchronisation status.
- Backup status.
- Selected system services.

## **15.3 Diagnostic workflow**

**Select problem → Run checks → Review findings → Receive recommendations → Approve corrective action → Verify result**

Not every diagnostic check can repair a problem automatically.

The interface must clearly distinguish:

- Checks that only inspect.
- Actions that change configuration.
- Actions that require administrator privileges.
- Actions that require a restart.
- Actions that require an external provider.

## **15.4 Diagnostic report**

Each report should contain:

| Field           | Description                          |
| --------------- | ------------------------------------ |
| Diagnostic ID   | Unique report identifier             |
| Device          | Affected computer or peripheral      |
| Category        | Problem area                         |
| Started         | Diagnostic start time                |
| Completed       | Diagnostic completion time           |
| Findings        | Observed results                     |
| Severity        | Informational, warning or critical   |
| Recommendations | Suggested next steps                 |
| Actions taken   | Changes actually performed           |
| Outcome         | Resolved, unresolved or inconclusive |

Diagnostic reports may be exported for support purposes, subject to data-minimisation and privacy controls.

# **16. Doku File Intelligence Assistant**

## **16.1 Purpose**

The File Intelligence Assistant gives users a conversational way to interact with their files and devices.

It is part of the broader Doku Intelligence experience, with System Guardian providing the relevant domain capabilities.

It must use the established Doku Intelligence and AI Assistant architecture rather than creating a separate AI engine.

## **16.2 Example interactions**

**File discovery**

User: "Find the quotation I saved for the new printer."

Doku: "I found two possible quotations. One is dated 8 November and the other 12 November. Would you like to inspect them?"

**File organisation**

User: "Help me organise the files in Downloads."

Doku: "I found documents, images, installers and several possible duplicates. I can prepare an organisation plan for your review."

**Storage management**

User: "What is taking up so much space?"

Doku: "Video files account for the largest portion of the selected drive. I can show you the largest files and their locations."

**Device troubleshooting**

User: "Why isn't my printer working?"

Doku: "The printer is detected, but its connection is not responding. I can run additional checks."

## **16.3 Assistant capabilities**

The assistant can:

- Search accessible files.
- Explain file properties.
- Summarise supported documents with appropriate permissions.
- Find files using natural language.
- Recommend folder structures.
- Prepare rename and move proposals.
- Explain storage usage.
- Guide device troubleshooting.
- Explain system-health indicators.
- Direct users to relevant System Guardian components.

## **16.4 Action boundaries**

The assistant must not:

- Delete files without explicit approval.
- Change protected system settings without authority.
- Execute files merely because they were discovered.
- Bypass device restrictions.
- Send private business files to an external provider without permission.
- Claim that a repair or change succeeded before verification.

For consequential operations, the assistant must invoke the relevant authorised service and follow its approval workflow.

# **17. Device Activity & Audit**

## **17.1 Purpose**

Device Activity provides a transparent record of significant device, file and system-management operations.

It supports troubleshooting, accountability and authorised administration.

## **17.2 Recorded activities**

Examples include:

- External device connected.
- External device safely removed.
- File moved.
- File renamed.
- Bulk file operation approved.
- File deletion.
- Storage cleanup completed.
- Application installed or removed.
- Printer configuration changed.
- Scanner configuration changed.
- Diagnostic task completed.
- Device restriction changed.
- Administrator operation performed.

Routine monitoring data should not automatically become a permanent record of every employee action.

## **17.3 Activity record fields**

| Field           | Description                            |
| --------------- | -------------------------------------- |
| Activity ID     | Unique record                          |
| Timestamp       | When the event occurred                |
| User or service | Responsible identity                   |
| Device          | Affected computer or hardware          |
| Activity type   | Operation category                     |
| Target          | File, folder, application or device    |
| Result          | Success, failure or partial completion |
| Approval        | Applicable approval record             |
| Details         | Relevant operational information       |

## **17.4 Privacy requirements**

- Employees must be informed about relevant activity logging.
- Logging must be limited to legitimate operational and security purposes.
- Access to records must be permission-controlled.
- Retention must follow organisational policy.
- Sensitive file content should not be copied into activity logs.
- Administrators must not use System Guardian for covert employee monitoring.

Security incidents and security-related evidence remain coordinated through Security Centre and Doku Trust services.

# **18. System Guardian Administration**

## **18.1 Purpose**

This section provides authorised administrators with controls over System Guardian behaviour.

It should not duplicate the full Enterprise Administration workspace.

## **18.2 Configuration areas**

### **Device policies**

- Permitted device categories.
- Removable-storage policy.
- Approved-device rules.
- External transfer restrictions.
- Device registration requirements.

### **File-management policies**

- Approved locations for automated organisation.
- File-operation approval requirements.
- Protected folder rules.
- Bulk operation limits.
- Recovery and undo policies.

### **Storage policies**

- Warning thresholds.
- Storage analysis frequency.
- Cleanup recommendation settings.
- Retention rules.

### **Application policies**

- Application installation authority.
- Update requirements.
- Approved application sources.
- Restricted applications.

### **Diagnostics policies**

- Permitted diagnostic operations.
- Administrator-only checks.
- Diagnostic report retention.
- Support-export controls.

### **Activity policies**

- Events to record.
- Retention periods.
- Permitted viewers.
- Export permissions.

## **18.3 Policy enforcement**

System Guardian must consume applicable policies from the Doku Configuration, Authority, Identity and Trust services.

It must not invent independent permission rules that conflict with platform-wide authority.

# **19. Integration with Doku Platform Services**

System Guardian is a consumer of established Doku platform capabilities.

| Platform service           | System Guardian responsibility                     |
| -------------------------- | -------------------------------------------------- |
| Identity Service           | Identify users and service identities              |
| Organisation Service       | Apply organisation and branch context              |
| Authority Service          | Authorise device and file operations               |
| Data Service               | Manage structured System Guardian records          |
| API Gateway                | Expose and consume approved APIs                   |
| Configuration Service      | Retrieve policies and preferences                  |
| Service Discovery          | Locate available providers and services            |
| Synchronisation Service    | Synchronise permitted records                      |
| Trust Service              | Record trusted activity and relevant evidence      |
| Deployment Service         | Manage Doku component deployment                   |
| Workspace API              | Support detachable and movable components          |
| Notification Service       | Deliver device and system alerts                   |
| Doku Intelligence Platform | Provide AI orchestration and model access          |
| Security Centre            | Coordinate threat assessment and incident response |
| Component Runtime          | Host approved System Guardian components           |

## **19.1 Operating-system integration boundary**

System Guardian requires a controlled integration layer between Doku and the host operating system.

This layer should provide supported abstractions for:

- Filesystem access.
- Storage discovery.
- Device discovery.
- Printer and scanner enumeration.
- Application inventory.
- Process information.
- System resource metrics.
- Network status.
- Safe device removal.
- Approved system configuration actions.

Platform-specific functionality must be isolated behind adapters rather than scattered throughout the KivyMD interface.

## **19.2 Recommended integration structure**

\
SYSTEM GUARDIAN UI\
&#x20;      │\
&#x20;      ▼\
SYSTEM GUARDIAN APPLICATION SERVICES\
&#x20;      │\
&#x20;      ├── File Management Service\
&#x20;      ├── File Intelligence Service\
&#x20;      ├── Storage Analysis Service\
&#x20;      ├── Device Management Service\
&#x20;      ├── Printer & Scanner Service\
&#x20;      ├── Application Inventory Service\
&#x20;      ├── System Monitoring Service\
&#x20;      └── Diagnostics Service\
&#x20;               │\
&#x20;               ▼\
&#x20;      OPERATING SYSTEM ADAPTERS\
&#x20;               │\
&#x20;               ▼\
&#x20;      WINDOWS / LINUX / macOS\


The operating-system adapter layer is responsible for translating Doku operations into platform-specific calls.

Doku's business logic must not rely directly on Windows-only or Linux-only functions.

# **20. User Roles and Permissions**

System Guardian supports role-based and context-aware access through the existing Doku Authority Service.

The following table describes typical access expectations. Actual permissions remain configurable by the organisation.

| Role                | Typical access                                                   |
| ------------------- | ---------------------------------------------------------------- |
| Business Owner      | View system health, manage approved settings and review activity |
| IT Administrator    | Full authorised device and system administration                 |
| Branch Manager      | View branch device status and approve permitted operations       |
| Printing Operator   | Access printers, scanners and relevant file operations           |
| Employee            | Browse permitted files and use approved devices                  |
| Security Officer    | View authorised security-related device information              |
| Doku System Service | Perform explicitly authorised background operations              |

### **20.1 Permission categories**

Permissions should be separated into distinct capabilities:

- View system information.
- Browse files.
- Preview files.
- Copy and move files.
- Rename files.
- Delete files.
- Manage external devices.
- Configure printers and scanners.
- Manage applications.
- Run diagnostics.
- Apply system changes.
- Manage policies.
- View activity records.
- Export diagnostic reports.

Viewing a device does not automatically grant permission to configure it. Similarly, viewing a file does not automatically grant permission to move or delete it.

### **20.2 Approval requirements**

Operations that may require additional approval include:

- Bulk file movement.
- Bulk deletion.
- Changes to removable-device restrictions.
- Uninstalling critical applications.
- Changing system-wide device settings.
- Disabling protection integrations.
- Modifying protected folders.
- Removing business-critical Doku components.

Approval requirements should be configurable within the limits imposed by platform security.

# **21. Notifications and Alerts**

System Guardian integrates with the global Doku Notification and Activity Centre.

## **21.1 Notification categories**

| Category       | Example                                                 |
| -------------- | ------------------------------------------------------- |
| Storage        | Main drive approaching its configured warning threshold |
| Device         | External drive connected                                |
| Printer        | Printer unavailable                                     |
| Scanner        | Scanner connection failed                               |
| Application    | Update available                                        |
| System         | Diagnostic check found a problem                        |
| File operation | Bulk organisation completed                             |
| Backup         | Backup operation failed                                 |
| Security       | Security assessment requires attention                  |

## **21.2 Severity levels**

- Informational.
- Attention required.
- Warning.
- Critical.

Severity should reflect operational impact and evidence, not simply the presence of an event.

## **21.3 Notification behaviour**

Users should be able to:

- Open the related component.
- Review the details.
- Dismiss permitted notifications.
- Configure notification preferences.
- Escalate an issue to an administrator.
- View related activity records.

Critical system or security warnings must not be silently suppressed by ordinary notification preferences where mandatory policies require visibility.

# **22. Workspace and Multi-Monitor Behaviour**

System Guardian follows the Doku Global Workspace Framework.

Its components should be independently usable and detachable where technically appropriate.

## **22.1 Suggested workspace profiles**

| Workspace profile       | Primary components                         |
| ----------------------- | ------------------------------------------ |
| Guardian Overview       | Dashboard, System Attention, Device Status |
| File Management         | File Explorer, Preview, File Intelligence  |
| Storage Maintenance     | Storage Manager, Duplicate Detection       |
| Device Administration   | External Devices, Printers & Scanners      |
| Technical Monitoring    | System Monitor, Diagnostics, Activity      |
| Application Maintenance | Application Manager, Component Status      |

## **22.2 Detachable components**

Examples:

- File Explorer can occupy the primary monitor.
- File Preview can be detached to a second monitor.
- File Intelligence can remain open alongside Explorer.
- System Monitor can remain visible during troubleshooting.
- Device Activity can be opened independently.

## **22.3 Context sharing**

Approved components may share context through the Workspace Context System.

Examples:

- Selecting a file in File Explorer opens it in Preview.
- Selecting a folder in Explorer updates Storage Analysis.
- Selecting a USB device opens its device details.
- Selecting a printer opens its management screen.
- Selecting a diagnostic alert opens the related troubleshooting workflow.

Context sharing must not bypass permissions. A component receiving a file or device reference must still verify the user's authority before performing an operation.

# **23. Offline and Synchronisation Behaviour**

System Guardian must preserve the Doku local-first design.

## **23.1 Available offline**

The following operations should remain available when supported by the local computer:

- Browse accessible local files.
- Preview supported local files.
- Copy, move and rename permitted local files.
- View connected local devices.
- Inspect local storage.
- Monitor local system resources.
- Run supported local diagnostics.
- Review locally retained activity records.
- Use locally available file-intelligence capabilities.

## **23.2 Reduced functionality offline**

Some operations may require connectivity:

- Cloud-based AI analysis.
- Remote device management.
- Centralised policy retrieval.
- Remote support.
- Cloud backup.
- Cross-device workspace synchronisation.
- External application update checks.

The interface must distinguish unavailable cloud features from local system failures.

## **23.3 Synchronisation rules**

Only appropriate Doku records and approved metadata should synchronise.

Private file contents must not be uploaded to Doku Prime simply because System Guardian is active.

Where a business chooses an authorised cloud storage or backup provider, transfers must follow the relevant consent, access and privacy policies.

# **24. Error, Loading and Recovery States**

Every major System Guardian component must implement consistent interface states.

| State                 | Expected behaviour                                      |
| --------------------- | ------------------------------------------------------- |
| Loading               | Show that information is being retrieved                |
| Empty                 | Explain that no devices, files or records are available |
| Permission denied     | Explain the missing authority                           |
| Device unavailable    | Identify the disconnected or inaccessible device        |
| Unsupported operation | Explain the platform or driver limitation               |
| Partial success       | Identify successful and failed operations               |
| Operation failed      | Explain the failure and available recovery              |
| Offline               | Show local functionality and unavailable services       |
| Stale information     | Display when the information was last updated           |
| Recovery required     | Provide a safe recovery procedure                       |

For long-running operations, display progress and allow cancellation where the underlying operation supports safe cancellation.

# **25. KivyMD UI Component Structure**

The implementation should reuse the established Doku V1 component library and design system.

Proposed component structure:

```

system_guardian/
│
├── manifest.py
├── component.py
│
├── screens/
│   ├── guardian_dashboard.py
│   ├── file_explorer.py
│   ├── file_intelligence.py
│   ├── storage_manager.py
│   ├── duplicate_detection.py
│   ├── external_devices.py
│   ├── printer_scanner_manager.py
│   ├── application_manager.py
│   ├── system_monitor.py
│   ├── diagnostics.py
│   └── activity_history.py
│
├── widgets/
│   ├── system_health_card.py
│   ├── storage_usage_card.py
│   ├── device_status_card.py
│   ├── file_list_item.py
│   ├── file_preview_panel.py
│   ├── file_action_toolbar.py
│   ├── organisation_proposal.py
│   ├── duplicate_group_card.py
│   ├── diagnostic_result_card.py
│   ├── device_detail_panel.py
│   └── activity_record_item.py
│
├── services/
│   ├── file_service.py
│   ├── file_intelligence_service.py
│   ├── storage_service.py
│   ├── duplicate_service.py
│   ├── device_service.py
│   ├── printer_service.py
│   ├── scanner_service.py
│   ├── application_service.py
│   ├── monitoring_service.py
│   ├── diagnostics_service.py
│   └── activity_service.py
│
├── adapters/
│   ├── operating_system_adapter.py
│   ├── filesystem_adapter.py
│   ├── storage_adapter.py
│   ├── device_adapter.py
│   ├── printer_adapter.py
│   ├── scanner_adapter.py
│   └── process_adapter.py
│
├── models/
│   ├── device.py
│   ├── file_record.py
│   ├── storage_volume.py
│   ├── application.py
│   ├── diagnostic_report.py
│   └── activity_record.py
│
├── permissions/
│   └── permission_definitions.py
│
└── tests/
    ├── test_file_service.py
    ├── test_storage_service.py
    ├── test_device_service.py
    ├── test_diagnostics_service.py
    └── test_permissions.py

```

This is a proposed component-level organisation, not a requirement to create every module in the initial implementation.

The final structure must align with the established Doku V1 project architecture and Component SDK.

# **26. Proposed API and Service Boundaries**

System Guardian should expose versioned APIs through the existing Doku API Gateway.

Illustrative endpoints:

| Endpoint                                        | Purpose                             |
| ----------------------------------------------- | ----------------------------------- |
| `GET /api/v1/system-guardian/overview`          | Retrieve dashboard information      |
| `GET /api/v1/system-guardian/devices`           | List accessible devices             |
| `GET /api/v1/system-guardian/storage`           | Retrieve storage information        |
| `GET /api/v1/system-guardian/files`             | Browse permitted files              |
| `GET /api/v1/system-guardian/files/{id}`        | Retrieve file metadata              |
| `POST /api/v1/system-guardian/files/operations` | Request an approved file operation  |
| `POST /api/v1/system-guardian/files/analyse`    | Request file analysis               |
| `GET /api/v1/system-guardian/duplicates`        | Retrieve duplicate groups           |
| `GET /api/v1/system-guardian/printers`          | List accessible printers            |
| `GET /api/v1/system-guardian/scanners`          | List accessible scanners            |
| `GET /api/v1/system-guardian/applications`      | List installed applications         |
| `GET /api/v1/system-guardian/monitoring`        | Retrieve system metrics             |
| `POST /api/v1/system-guardian/diagnostics`      | Start an authorised diagnostic      |
| `GET /api/v1/system-guardian/activity`          | Retrieve permitted activity records |

These endpoints are illustrative contracts. They must be reconciled with the existing API specification before implementation.

## **26.1 File-operation execution**

File operations must be validated by the backend and executed through the controlled operating-system integration layer.

The execution process should verify:

1. The requesting identity.
2. The user's authority.
3. The organisation and device context.
4. The source and destination paths.
5. The operation type.
6. Any approval requirements.
7. File access and conflict conditions.
8. The result of the actual operating-system operation.

The UI must not be trusted as the security boundary.

## **26.2 Long-running operations**

Operations such as storage analysis, duplicate detection and large file transfers should use persistent task records.

The interface should retrieve:

- Task ID.
- Current status.
- Progress.
- Start time.
- Completion time.
- Result.
- Failure information.
- Cancellation availability.

This follows the existing Doku task orchestration and durable-workflow architecture.

# **27. Security and Privacy Requirements**

System Guardian handles access to potentially sensitive business files and computer resources. Security must therefore be enforced throughout its operation.

### **27.1 Mandatory requirements**

- All file operations must respect operating-system permissions.
- Doku must enforce its own user and organisation authority.
- Sensitive file access must follow applicable data-classification policies.
- External devices must be treated as untrusted until assessed.
- Executable content must never run automatically.
- File transfers must follow organisation policies.
- Destructive operations require appropriate approval.
- Diagnostic exports must be reviewed for sensitive information.
- Device-management operations must be recorded where appropriate.
- Third-party components must not receive unrestricted filesystem access.
- System Guardian must not expose unrestricted administrative access through its interface.

### **27.2 File and device protection**

The System Guardian must coordinate with Security Centre for:

- File security assessments.
- Malware detection results.
- Quarantine status.
- Suspicious external devices.
- Application security alerts.
- Device trust status.
- Security incidents involving files or hardware.

Security Centre remains authoritative for security incidents and threat-response decisions.

### **27.3 Data protection**

Doku Prime must not receive private business files or their contents.

Where AI analysis requires an external provider, the applicable privacy and authority controls must be enforced before any transfer.

# **28. V1 Implementation Scope**

System Guardian is part of the larger Doku vision, but its first implementation must remain practical.

The following scope distinguishes essential initial functionality from later capabilities.

## **28.1 V1 requirements**

V1 core

| Capability          | Initial implementation                                    |
| ------------------- | --------------------------------------------------------- |
| Guardian Dashboard  | Basic system and device overview                          |
| File Explorer       | Browse, search, preview and basic file operations         |
| File Preview        | PDF, images and supported common document formats         |
| Storage Manager     | Drive capacity and storage usage                          |
| File Intelligence   | Basic search and AI-assisted organisation proposals       |
| Duplicate Detection | Exact duplicate identification using file hashes          |
| External Devices    | Detect, browse and safely remove supported USB storage    |
| Printers            | Detect printers, show status and access print queues      |
| Scanners            | Detect supported scanners and initiate scan workflows     |
| Application Manager | Basic installed-application inventory                     |
| System Monitor      | CPU, memory and storage monitoring                        |
| Diagnostics         | Basic computer, printer and scanner checks                |
| Activity & History  | Record significant file and device operations             |
| Permissions         | Integration with existing Identity and Authority services |

## **28.2 Later enhancements**

Post-V1

- Advanced semantic document search.
- Image similarity detection.
- Advanced document similarity detection.
- AI-generated folder organisation rules.
- Advanced storage forecasting.
- Advanced application vulnerability analysis.
- Sophisticated hardware health diagnostics.
- Remote device management.
- Advanced multi-computer administration.
- Centralised device fleet management.
- Automated maintenance policies.
- Advanced cross-device file discovery.
- Enterprise-wide device analytics.

## **28.3 V1 implementation restrictions**

The initial release must not attempt to:

- Build a proprietary antivirus engine.
- Replace the operating system's full file manager.
- Build a complete application store.
- Provide unrestricted system administration.
- Develop custom printer or scanner drivers.
- Implement unrestricted remote computer control.
- Automatically delete or reorganise business files.
- Implement enterprise-wide endpoint management.

The purpose of V1 is to establish a reliable, useful device and file-management foundation.

# **29. Acceptance Criteria**

System Guardian V1 is ready for release when the following conditions are met.

## **29.1 Dashboard**

- Displays the current computer's basic health information.
- Displays storage capacity and available space.
- Shows supported connected devices.
- Displays relevant warnings and attention items.
- Clearly distinguishes unavailable information from healthy status.

## **29.2 File Explorer**

- Browses permitted local folders.
- Supports common file operations.
- Provides supported file previews.
- Respects operating-system permissions.
- Handles failed and partially completed operations.
- Provides confirmation for destructive operations.

## **29.3 File Intelligence**

- Searches accessible files.
- Produces explainable organisation suggestions.
- Shows proposed changes before execution.
- Requires approval before changing files.
- Records significant approved operations.

## **29.4 Storage and duplicates**

- Displays available storage devices.
- Calculates storage usage reliably.
- Identifies exact duplicate files using content hashes.
- Shows duplicate locations.
- Never automatically deletes duplicates.

## **29.5 Devices**

- Detects supported external storage.
- Provides permitted file-transfer operations.
- Supports safe removal.
- Detects supported printers and scanners.
- Displays device status.
- Integrates with Printing Centre workflows.

## **29.6 Monitoring and diagnostics**

- Displays basic processor and memory metrics.
- Displays storage information.
- Runs supported diagnostic checks.
- Presents understandable diagnostic findings.
- Does not claim unverified repairs.

## **29.7 Security and privacy**

- Uses Doku Identity and Authority services.
- Enforces operating-system file permissions.
- Coordinates security assessments through Security Centre.
- Does not automatically execute files from external storage.
- Protects private business files from unauthorised external transmission.
- Maintains appropriate activity records.
- Does not provide covert employee monitoring.

## **29.8 Workspace integration**

- Uses the established Doku UI shell.
- Supports the approved workspace layout system.
- Supports detachable components where applicable.
- Supports multiple monitors through Workspace Manager.
- Respects the user's existing permissions when sharing context between components.

# **30. Proposed System Guardian UI Decision Register**

The following decisions are proposed for formal review. They are not automatically considered accepted architectural decisions.

| ID        | Proposed decision                                                                                                  | Rationale                                                                |
| --------- | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| SG-UI-001 | System Guardian is Doku's unified device and file-management workspace.                                            | Establishes a clear product boundary.                                    |
| SG-UI-002 | Security Centre remains authoritative for security incidents and threat response.                                  | Avoids duplicated security responsibilities.                             |
| SG-UI-003 | File Explorer supports common file-management operations inside Doku.                                              | Provides a unified working environment.                                  |
| SG-UI-004 | File Intelligence uses an analyse–recommend–approve–execute workflow.                                              | Protects business files from unintended changes.                         |
| SG-UI-005 | Bulk file operations require explicit review and approval.                                                         | Reduces accidental data loss.                                            |
| SG-UI-006 | Duplicate Detection uses content hashes for exact duplicate identification.                                        | Improves detection reliability.                                          |
| SG-UI-007 | Similarity-based duplicate suggestions must be distinguished from exact duplicates.                                | Prevents misleading recommendations.                                     |
| SG-UI-008 | External storage is treated as untrusted until assessed.                                                           | Reduces removable-device risks.                                          |
| SG-UI-009 | Automatic execution of external-device content is prohibited.                                                      | Prevents unintended execution.                                           |
| SG-UI-010 | Printer and scanner administration belongs to System Guardian, while printing workflows remain in Printing Centre. | Maintains clear responsibilities.                                        |
| SG-UI-011 | Application inventory is provided by System Guardian.                                                              | Centralises device software visibility.                                  |
| SG-UI-012 | Doku component installation and updates remain under the Component Runtime and Deployment Service.                 | Prevents duplicated deployment infrastructure.                           |
| SG-UI-013 | System monitoring must respect employee privacy.                                                                   | Prevents covert surveillance.                                            |
| SG-UI-014 | File and device operations must use existing Doku authority services.                                              | Maintains platform-wide security consistency.                            |
| SG-UI-015 | System Guardian uses operating-system adapters for cross-platform support.                                         | Prevents platform-specific logic from spreading through the application. |
| SG-UI-016 | Doku Prime must not receive private business file contents.                                                        | Preserves the established privacy boundary.                              |
| SG-UI-017 | System Guardian must support local-first operation.                                                                | Maintains offline usability.                                             |
| SG-UI-018 | Significant device and file operations should be recorded.                                                         | Supports troubleshooting and accountability.                             |
| SG-UI-019 | Destructive operations should offer recovery where technically possible.                                           | Reduces the impact of user mistakes.                                     |
| SG-UI-020 | System Guardian components must follow the Doku Global Workspace Framework.                                        | Maintains a consistent desktop experience.                               |

# **31. Final Product Definition**

System Guardian is the operational environment through which users understand, manage and maintain the computer and connected devices supporting their Doku installation.

It brings together file management, intelligent organisation, storage analysis, device administration, application visibility and system diagnostics.

Its most important intelligent capability is File Intelligence: the ability to help users find, understand and organise their files through natural conversation while preserving their control over business information.

Its most important architectural principle is separation of responsibility:

- System Guardian manages the computer, files and devices.
- Security Centre coordinates protection and security response.
- Printing Centre manages printing and scanning business workflows.
- Doku Intelligence provides AI assistance through the established intelligence platform.
- Platform Core provides identity, authority, data, trust and configuration services.
- Workspace Manager controls how System Guardian components are arranged and displayed.

System Guardian must make computer management easier without compromising privacy, security, reliability or user authority.

**End of Doku V1 System Guardian & Device Manager UI Specification.**

## **Next document in the UI design sequence**

**Doku V1 — Workspace Manager UI Specification**

This will define the environment that brings all Doku workspaces together: detachable components, multiple monitors, docking, floating panels, saved layouts, workspace profiles, session restoration, component positioning and AI-assisted workspace management.

It is a foundational interface specification because every Doku division depends on the same workspace environment.