Next is the **Doku V1 Creative Studio UI Specification**.

This is one of Doku's most important creative environments. It defines how users create documents and visual designs, work with AI, edit content manually, manage creative assets and produce professional outputs for printing, publishing and business use.

The specification incorporates the established principles of **Live AI Creation**, **AI Creation Mode**, **Manual Creative Mode**, the **AI Action Timeline**, and Doku's unified creative workspace.

**Proposed filename:** `DOKU_V1_CREATIVE_STUDIO_UI_SPECIFICATION.md`

# **DOKU V1 CREATIVE STUDIO UI SPECIFICATION**

```
# Doku V1 Creative Studio UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Creative Studio UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Architecture:** Doku V1 Modular Monolith

---

# 1. Purpose

Doku Creative Studio is the unified creative production
environment within the Doku application.

It enables users to create, edit, format, design, review
and export creative materials using a combination of
manual tools and AI assistance.

It must serve both users with professional creative
experience and ordinary business users who may have
little or no design experience.

The Creative Studio should make professional creative
production accessible without requiring users to learn
multiple complicated applications.

Examples of content users should be able to produce include:

## 1.1 Business Documents

- Business letters.
- Reports.
- Business proposals.
- Quotations.
- Invoices and statements where applicable.
- Business plans.
- Meeting minutes.
- Applications.
- Resumes and CVs.
- Cover letters.
- Employment documents.
- Project reports.
- Presentations.
- Certificates.
- Forms.
- Brochures.

## 1.2 Graphic Designs

- Posters.
- Flyers.
- Invitations.
- Banners.
- Business cards.
- Logos.
- Product advertisements.
- Promotional materials.
- Church programmes.
- Funeral programmes.
- School materials.
- Event programmes.
- Menus.
- Labels.
- Signage.
- Social media graphics.

## 1.3 Photo and Image Editing

- Photo enhancement.
- Background removal.
- Image cropping.
- Image resizing.
- Colour correction.
- Image composition.
- Photo restoration where supported.
- Image generation.
- Image manipulation.
- Image preparation for printing.

## 1.4 Publishing and Presentation

- PDF documents.
- Digital publications.
- Slide presentations.
- Printable booklets.
- Multi-page documents.
- Marketing materials.
- Digital catalogues.

## 1.5 Future Creative Capabilities

The architecture should accommodate:

- Vector illustration.
- Advanced photo editing.
- Video production.
- Animation.
- Desktop publishing.
- Advanced page layout.
- 3D design.
- Advanced typography.
- Motion graphics.

These capabilities do not all need to be implemented
in the initial V1 release.

---

# 2. Core Design Philosophy

Doku Creative Studio must not feel like a collection
of unrelated editing tools.

It should provide one unified creative environment
with different specialised workspaces.

The user should be able to move between document
production, graphic design, photo editing and other
creative tasks without leaving the Doku environment.

The underlying creative engines may differ, but the
user experience should remain consistent.

## 2.1 Unified Creative Environment

The Creative Studio is one Doku division.

It provides specialised workspaces for different
creative activities.

The user does not need to open a separate application
for every creative task.

## 2.2 AI and Human Collaboration

AI should be a genuine creative collaborator.

It should be capable of:

- Understanding creative instructions.
- Generating content.
- Editing existing content.
- Creating design layouts.
- Suggesting improvements.
- Applying formatting.
- Generating visual assets.
- Revising selected elements.
- Explaining its design decisions.

The user must remain able to intervene.

## 2.3 Direct Manipulation

Users must be able to interact directly with creative
content.

Examples:

- Select text.
- Move objects.
- Resize images.
- Change colours.
- Adjust typography.
- Edit document sections.
- Modify layouts.
- Rearrange pages.
- Change object positioning.

AI assistance must not remove direct user control.

## 2.4 Reversible Creative Operations

Creative operations should support:

- Undo.
- Redo.
- Change review.
- Accept.
- Reject.
- Pause.
- Resume.
- Stop.

Where practical, operations should be reversible
without destroying unrelated user work.

## 2.5 Progressive Complexity

A beginner should be able to create a professional
flyer using a template and conversational instructions.

An experienced designer should have access to more
detailed controls.

The interface must reveal complexity progressively.

---

# 3. Creative Studio Global UI Architecture

Creative Studio uses the established Doku global shell
and Workspace Manager.

The Creative Studio contains six primary interface regions:

1. Creative Navigation.
2. Creative Command Bar.
3. Creative Canvas or Document Workspace.
4. Properties and Formatting Panel.
5. Creative Asset Library.
6. Doku Creative Assistant.

Additional panels can be opened, detached, resized,
rearranged and moved to other monitors.

## 3.1 Default Workspace Layout

 ---------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                        |
|---------------------------------------------------------------|
| Creative Studio | Document | Save | Undo | Redo | Export      |
|---------------------------------------------------------------|
| Creative       | Main Creative Workspace      | Properties   |
| Navigation     |                               |              |
|                |                               |              |
| Projects       |       DOCUMENT / CANVAS       | Dimensions   |
| Templates      |                               | Typography   |
| Documents      |                               | Colours      |
| Graphic Design |                               | Position     |
| Photo Editing  |                               | Effects      |
| Presentations  |                               |              |
| Assets         |                               |              |
|                |-------------------------------|--------------|
|                | Pages / Layers / Objects     | Asset Library|
|---------------------------------------------------------------|
| DOKU CREATIVE ASSISTANT                                       |
 ---------------------------------------------------------------

The actual layout depends on the active creative workspace.

For example, a document workspace prioritises pages,
text and formatting, while a graphic design workspace
prioritises the canvas, layers and visual properties.

## 3.2 Detachable Panels

The following panels should support independent placement:

- Properties.
- Layers.
- Pages.
- Assets.
- AI Assistant.
- AI Action Timeline.
- Document Outline.
- Colour Palette.
- Typography.
- Export Settings.
- Creative History.

This allows users to work across multiple monitors.

---

# 4. Creative Navigation

The navigation panel provides access to the different
creative environments.

Creative Studio
|
|-- Home
|
|-- Create
|   |-- Document
|   |-- Graphic Design
|   |-- Photo Editing
|   |-- Presentation
|   |-- Vector Design
|
|-- My Projects
|
|-- Recent Work
|
|-- Templates
|
|-- Assets
|
|-- Brand Library
|
|-- Shared Projects
|
|-- Archived Projects
|
|-- Creative Settings

The navigation should adapt to installed capabilities.

Features that are not implemented or installed must
not appear as fully functional workspaces.

## 4.1 Creative Home

The home screen provides:

- New project.
- Recent projects.
- Saved templates.
- Recommended templates.
- Shared projects.
- Draft projects.
- Recently generated assets.
- Creative tutorials.
- Doku suggestions.

## 4.2 New Project

Users can start with:

1. Blank project.
2. Template.
3. Existing project.
4. Uploaded document.
5. Uploaded image.
6. AI-generated project.

The project type determines the available tools
and workspace layout.

---

# 5. Creative Command Bar

The Command Bar contains global creative controls.

## 5.1 Common Controls

- Project title.
- Save status.
- Undo.
- Redo.
- Zoom.
- Workspace mode.
- AI activity indicator.
- Share.
- Export.
- Print.
- More actions.

## 5.2 Save Status

Possible states:

- Saved.
- Saving.
- Unsaved Changes.
- Save Failed.
- Offline Changes Pending.
- Sync Required.

Users must not be told that work is saved until
the backend or local persistence layer confirms it.

## 5.3 Undo and Redo

Undo and redo should account for:

- Manual edits.
- AI-generated edits.
- Object changes.
- Formatting changes.
- Page changes.
- Layout changes.

AI operations should be represented as identifiable
creative transactions wherever practical.

---

# 6. Creative Project Management

A creative project is the main organisational unit
for a piece of creative work.

Examples:

- A business flyer.
- A company profile.
- A CV.
- A school report.
- A church programme.
- A presentation.
- A product catalogue.

## 6.1 Project Information

Each project should contain:

- Project ID.
- Project name.
- Project type.
- Owner.
- Created date.
- Last modified date.
- Project status.
- Document dimensions.
- Page count where applicable.
- Associated assets.
- Version history.
- Export history.

## 6.2 Project Lifecycle

Proposed lifecycle:

Created
  |
  v
Editing
  |
  v
Review
  |
  v
Approved
  |
  v
Exported
  |
  v
Archived

Projects may return to Editing after review or export.

Approval is optional for personal work and may be
required for organisation-controlled creative projects.

## 6.3 Project Status

- Draft.
- In Progress.
- Awaiting Review.
- Approved.
- Exported.
- Archived.

## 6.4 Project Versioning

Doku should preserve meaningful project versions.

Version records should identify:

- Version number.
- Date.
- Author.
- Description.
- Significant changes.
- Associated assets.

Users should be able to restore an earlier version
without deleting the current version.

## 6.5 Project Recovery

Doku should support:

- Automatic recovery checkpoints.
- Recovery after application crashes.
- Recovery of unsaved local changes where possible.
- Version restoration.
- Clear recovery notifications.

---

# 7. Document Production Workspace

Document Production is a major V1 workspace.

It provides tools for creating and editing text-based
documents.

## 7.1 Interface Layout

 ---------------------------------------------------------------
| Document | Save | Undo | Redo | Zoom | AI Mode | Export        |
|---------------------------------------------------------------|
| Document       | Document Page                | Formatting     |
| Navigation     |                               |                |
|                |                               | Font           |
| Outline        |                               | Size           |
| Pages          |        PAGE CANVAS           | Colour         |
| Templates      |                               | Alignment      |
|                |                               | Spacing        |
|                |                               | Margins        |
|---------------------------------------------------------------|
| Page Navigation / Document Status                              |
|---------------------------------------------------------------|
| DOKU DOCUMENT ASSISTANT                                       |
 ---------------------------------------------------------------

## 7.2 Document Navigation

The left panel provides:

- Document outline.
- Page thumbnails.
- Section navigation.
- Search results.
- Templates.

## 7.3 Document Canvas

The central canvas displays the editable document.

It should support:

- Text editing.
- Paragraph selection.
- Text formatting.
- Images.
- Tables.
- Shapes.
- Headers.
- Footers.
- Page numbers.
- Page breaks.
- Section breaks.
- Page margins.

## 7.4 Formatting Panel

Formatting options include:

### Typography

- Font family.
- Font size.
- Bold.
- Italic.
- Underline.
- Strikethrough.
- Text colour.
- Highlight.
- Character spacing where supported.

### Paragraph Formatting

- Alignment.
- Line spacing.
- Paragraph spacing.
- Indentation.
- Bullets.
- Numbering.
- Borders.
- Background shading.

### Page Formatting

- Paper size.
- Orientation.
- Margins.
- Columns.
- Page colour.
- Headers.
- Footers.

## 7.5 Document Outline

The outline should automatically identify recognised
document headings.

Users can:

- Navigate to sections.
- Rearrange sections.
- Rename headings.
- Add headings.
- Collapse sections.

## 7.6 Document Templates

Template categories include:

- Business.
- Education.
- Personal.
- Employment.
- Government applications.
- Reports.
- Church.
- Community.
- Legal-style forms where appropriate.
- Marketing.

Templates should support localised content.

PNG-specific document templates may be included
after their requirements and wording are verified.

Doku must not present generated legal or government
documents as officially approved unless that status
has been verified.

## 7.7 Document Export

V1 export formats:

- PDF.
- DOCX where supported.
- Plain text.
- PNG for selected pages where appropriate.

Export must preserve document layout as closely
as the selected format allows.

---

# 8. Graphic Design Workspace

Graphic Design is a major creative workspace for
creating visual materials.

## 8.1 Supported Design Types

- Posters.
- Flyers.
- Invitations.
- Business cards.
- Banners.
- Certificates.
- Logos.
- Advertisements.
- Event programmes.
- Church programmes.
- Funeral programmes.
- Product labels.
- Menus.
- Social media graphics.

## 8.2 Interface Layout

 ---------------------------------------------------------------
| Design | Save | Undo | Redo | Zoom | AI Mode | Export          |
|---------------------------------------------------------------|
| Tools          | Design Canvas               | Properties      |
|                |                              |                 |
| Select         |                              | Position        |
| Text           |                              | Dimensions      |
| Image          |         ARTBOARD            | Fill            |
| Shape          |                              | Stroke          |
| Crop           |                              | Typography      |
| Background     |                              | Effects         |
|                |                              |                 |
|---------------------------------------------------------------|
| Pages / Artboards / Layers / Objects                           |
|---------------------------------------------------------------|
| ASSETS                         | DOKU DESIGN ASSISTANT       |
 ---------------------------------------------------------------

## 8.3 Canvas

The canvas should support:

- Artboards.
- Multiple objects.
- Text objects.
- Image objects.
- Shapes.
- Backgrounds.
- Guides.
- Rulers.
- Alignment guides.
- Grid and snapping.
- Zoom and pan.
- Object selection.
- Object grouping.

## 8.4 Object Manipulation

Users should be able to:

- Move objects.
- Resize objects.
- Rotate objects.
- Duplicate objects.
- Align objects.
- Distribute objects.
- Group objects.
- Ungroup objects.
- Lock objects.
- Hide objects.
- Delete objects.

Transformations should support undo and redo.

## 8.5 Layer Management

Each design project should have a layer/object panel.

Example:

Design
|
|-- Background
|-- Logo
|-- Main Heading
|-- Supporting Text
|-- Product Image
|-- Decorative Shapes
|-- Footer

Users should be able to reorder layers and manage
visibility and locking.

## 8.6 Design Properties

Properties should adapt to the selected object.

For text:

- Font.
- Size.
- Weight.
- Colour.
- Alignment.
- Spacing.
- Text box dimensions.

For images:

- Dimensions.
- Crop.
- Rotation.
- Opacity.
- Position.
- Image adjustments.

For shapes:

- Fill.
- Stroke.
- Stroke width.
- Corner radius where applicable.
- Position.
- Dimensions.

## 8.7 Colour Management

V1 should support:

- Colour picker.
- Hexadecimal colour entry.
- RGB controls.
- Saved palettes.
- Brand colours.
- Recent colours.

Advanced print colour management and CMYK workflows
may require additional implementation beyond basic V1.

Doku must distinguish screen colours from actual
printer output.

---

# 9. Photo Editing Workspace

The Photo Editing workspace provides practical
image manipulation and enhancement.

## 9.1 V1 Capabilities

- Open image.
- Crop.
- Resize.
- Rotate.
- Flip.
- Adjust brightness.
- Adjust contrast.
- Adjust saturation.
- Adjust exposure where supported.
- Basic colour correction.
- Basic sharpening.
- Background removal where an appropriate engine
  is available.
- Image export.

## 9.2 Interface Layout

 ---------------------------------------------------------------
| Photo | Save | Undo | Redo | Zoom | AI Enhance | Export        |
|---------------------------------------------------------------|
| Tools          | Image Canvas               | Adjustments     |
|                |                              |                 |
| Crop           |                              | Brightness      |
| Resize         |          IMAGE             | Contrast        |
| Rotate         |                              | Saturation      |
| Background     |                              | Colour          |
| Effects        |                              | Sharpness       |
|                |                              |                 |
|---------------------------------------------------------------|
| Original / Edited Preview                                      |
|---------------------------------------------------------------|
| DOKU PHOTO ASSISTANT                                           |
 ---------------------------------------------------------------

## 9.3 Non-Destructive Editing

Where practical, image edits should be represented
as reversible operations.

The original image should be preserved.

Users should be able to:

- Compare original and edited images.
- Undo adjustments.
- Restore original.
- Save an edited copy.
- Export a flattened result.

## 9.4 AI Photo Assistance

AI may assist with:

- Background removal.
- Image enhancement.
- Image restoration.
- Object removal where supported.
- Image generation.
- Image expansion where supported.

The system must clearly distinguish between
actual image edits and AI-generated replacement content.

---

# 10. Presentation Workspace

The Presentation workspace supports creation of
slide-based presentations.

## 10.1 V1 Capabilities

- Create slides.
- Select slide layouts.
- Add text.
- Add images.
- Add shapes.
- Add charts where supported.
- Reorder slides.
- Duplicate slides.
- Add speaker notes.
- Export to PDF.
- Export to PPTX where supported.

## 10.2 Layout

 ---------------------------------------------------------------
| Presentation | Save | Undo | Redo | Present | Export           |
|---------------------------------------------------------------|
| Slide List    | Slide Canvas               | Properties       |
|               |                             |                  |
| Slide 1       |                             | Layout           |
| Slide 2       |        CURRENT SLIDE       | Background       |
| Slide 3       |                             | Typography       |
| Slide 4       |                             | Position         |
|               |                             |                  |
|---------------------------------------------------------------|
| Speaker Notes                                                   |
|---------------------------------------------------------------|
| DOKU PRESENTATION ASSISTANT                                    |
 ---------------------------------------------------------------

## 10.3 AI Presentation Creation

The user may provide a topic and request a presentation.

Doku may:

1. Interpret the topic.
2. Propose a presentation outline.
3. Generate slide content.
4. Suggest layouts.
5. Select suitable visual assets.
6. Generate speaker notes.
7. Assemble a draft presentation.

The user must be able to edit the generated result.

AI must not fabricate research findings or statistics.

Where factual information is required, source material
must be provided or verified through an approved
research workflow.

---

# 11. Vector Design Workspace

Vector Design is a planned specialised workspace.

It should support the future development of:

- Vector shapes.
- Paths.
- Nodes.
- Curves.
- Stroke controls.
- Fill controls.
- Layers.
- Text paths.
- SVG import.
- SVG export.

Advanced vector editing is not mandatory for the
initial V1 release.

The architecture should allow a vector engine
to integrate with the Creative Studio.

---

# 12. Creative Asset Library

The Asset Library is the shared asset management
environment for Creative Studio.

It provides access to:

- Uploaded images.
- Generated images.
- Logos.
- Brand assets.
- Fonts.
- Icons.
- Backgrounds.
- Templates.
- Illustrations.
- Reusable design elements.
- Project-specific assets.

## 12.1 Asset Organisation

Assets may be organised by:

- Business.
- Department.
- Project.
- Category.
- Campaign.
- Brand.
- Folder.
- Tags.

## 12.2 Asset Information

Each asset may contain:

- Asset ID.
- Name.
- Type.
- File format.
- Dimensions.
- File size.
- Owner.
- Source.
- Creation date.
- Licence information where known.
- Associated projects.

## 12.3 Asset Operations

Users may:

- Upload.
- Preview.
- Search.
- Filter.
- Rename.
- Organise.
- Duplicate.
- Reuse.
- Export.
- Archive.

Deleting an asset that is used by an existing project
must require appropriate confirmation and dependency checks.

## 12.4 Generated Asset Provenance

AI-generated assets should record:

- Generation reference.
- Creation date.
- Generating service where available.
- User or project that requested generation.
- Relevant licence or provider metadata where available.

Doku must not make unsupported copyright or commercial
licensing guarantees.

---

# 13. Brand Library

The Brand Library provides reusable business identity
and visual branding resources.

It should contain:

- Business logo.
- Alternative logo versions.
- Brand colours.
- Typography preferences.
- Brand imagery.
- Approved design templates.
- Business identity assets.

## 13.1 Brand Profiles

An organisation may have multiple brand profiles.

For example:

- Main business brand.
- Product brand.
- Branch-specific brand.
- Campaign brand.

## 13.2 Brand Application

Users may apply brand profiles to:

- Flyers.
- Posters.
- Business cards.
- Documents.
- Presentations.
- Advertisements.
- Other supported projects.

AI may recommend brand-consistent layouts.

Users retain control over final creative decisions.

---

# 14. Doku Creative Intelligence

Doku Creative Intelligence coordinates the specialised
creative capabilities available within Creative Studio.

It should provide one consistent assistant experience
across the different workspaces.

## 14.1 Creative Intelligence Capabilities

- Natural-language creative instructions.
- Document writing.
- Document formatting.
- Design generation.
- Image generation.
- Image editing.
- Layout recommendations.
- Content rewriting.
- Design critique.
- Brand consistency assistance.
- Creative quality checks.
- Export preparation.

## 14.2 Specialised Creative Engines

The architecture should support replaceable engines
for different creative tasks.

Examples:

- Document Engine.
- Layout Engine.
- Image Generation Engine.
- Image Editing Engine.
- Typography Engine.
- Vector Engine.
- Presentation Engine.
- OCR and Document Understanding Engine.

These are logical capabilities and do not require
one separate AI model for every engine.

Doku Intelligence Platform handles model selection,
routing and orchestration.

## 14.3 Creative Task Orchestration

A creative request may involve several capabilities.

Example:

"Create a promotional flyer for our stationery shop."

Doku may:

1. Interpret the request.
2. Identify the required design format.
3. Gather available business branding.
4. Ask for or use supplied promotional details.
5. Generate draft text.
6. Generate or select visual assets.
7. Create a layout.
8. Assemble editable design objects.
9. Run layout and content checks.
10. Present the draft for user review.

The final result must remain editable.

## 14.4 Creative Assistant Context

The assistant should understand:

- Current project.
- Active workspace.
- Selected object.
- Current page.
- Current text selection.
- Active brand profile.
- Available assets.
- Current user instructions.

Context access must follow permissions.

---

# 15. AI Creation Mode

AI Creation Mode is designed for users who want
Doku to lead the creative process.

The user provides the objective and instructions.

Doku performs creative operations while keeping
the user informed and in control.

## 15.1 Activation

Users can activate AI Creation Mode through:

- Command Bar.
- Creative Assistant.
- Workspace mode selector.
- Project creation workflow.

## 15.2 AI Creation Workflow

User Instruction
      |
      v
Request Interpretation
      |
      v
Creative Planning
      |
      v
Asset and Content Preparation
      |
      v
Creative Operations
      |
      v
Validation
      |
      v
User Review
      |
      v
Accept / Revise / Reject

## 15.3 AI Creation Controls

The interface must provide:

- Start.
- Pause.
- Resume.
- Stop.
- Undo.
- Review.
- Accept.
- Reject.
- Revise.

## 15.4 AI Progress Visibility

The user should see meaningful activity such as:

- Preparing document structure.
- Drafting content.
- Creating layout.
- Applying typography.
- Placing images.
- Adjusting spacing.
- Checking page layout.

Progress messages must reflect real operations.

Doku must not simulate work that has not occurred.

## 15.5 User Intervention

The user may interrupt the AI at any point.

Examples:

- Change the colour scheme.
- Replace an image.
- Rewrite a heading.
- Move an object.
- Change the page size.
- Stop the current operation.

The AI must re-evaluate its plan using the
current project state.

It must not blindly overwrite user changes.

---

# 16. Manual Creative Mode

Manual Creative Mode is designed for users who want
to lead the creative process themselves.

AI remains available as an optional assistant.

## 16.1 Manual Mode Capabilities

- Direct text editing.
- Direct object manipulation.
- Manual layout.
- Manual typography.
- Manual image editing.
- Manual asset placement.
- Manual page arrangement.
- Manual colour selection.
- Manual export settings.

## 16.2 AI Assistance

The user may request help with a selected element.

Examples:

- Improve this paragraph.
- Suggest better colours.
- Align these objects.
- Remove the background.
- Improve this layout.
- Rewrite this heading.
- Generate a matching image.

The assistant should operate within the user's
requested scope.

It should not make broad unrequested changes.

## 16.3 Mode Switching

Users can switch between AI Creation Mode
and Manual Creative Mode.

Switching modes must not:

- Lose unsaved changes.
- Reset the project.
- Destroy editing history.
- Remove existing assets.
- Change project ownership.

Both modes operate on the same underlying project.

---

# 17. Live AI Creation

Live AI Creation is a defining capability of
Doku Creative Studio.

It allows users to observe AI actively creating
or editing content within the actual editable
creative workspace.

This is not a video playback of an AI-generated result.

The AI must perform genuine operations on the
project's underlying document or design model.

## 17.1 Live Creation Interface

 ---------------------------------------------------------------
| AI CREATION ACTIVE       Pause   Stop   Undo   Review          |
|---------------------------------------------------------------|
|                                                               |
|                  LIVE CREATIVE CANVAS                         |
|                                                               |
|       AI-generated or edited content appears here             |
|                                                               |
|---------------------------------------------------------------|
| AI ACTION TIMELINE                                             |
| 1. Created document structure                    Completed    |
| 2. Added main heading                             Completed    |
| 3. Applied typography                             Completed    |
| 4. Inserted image                                 In Progress  |
| 5. Adjusted spacing                               Pending      |
|---------------------------------------------------------------|
| CREATIVE ASSISTANT                                             |
 ---------------------------------------------------------------

## 17.2 Genuine Creative Operations

Examples:

- Insert paragraph.
- Replace selected text.
- Create heading.
- Add image.
- Create shape.
- Move object.
- Resize object.
- Apply formatting.
- Create page.
- Change layout.
- Add table.
- Update colours.

Each operation must affect the actual editable project.

## 17.3 Operation State

Every AI operation should have a state:

- Proposed.
- Queued.
- Executing.
- Completed.
- Failed.
- Cancelled.
- Reverted.

The user should be able to distinguish completed
operations from proposed or pending operations.

## 17.4 User Editing During AI Work

Users must be able to edit the project while AI
is working, subject to safe operation boundaries.

The system must handle concurrent changes.

A practical V1 approach is to use:

- Project version references.
- Object identifiers.
- Operation identifiers.
- Version checks.
- Conflict detection.
- Explicit conflict resolution.

If the user modifies an object that an AI operation
is about to replace, the system must not silently
overwrite the user's modification.

## 17.5 Pause and Resume

When paused:

- No new AI operations should begin.
- Current operations should reach a safe checkpoint
  or be cancelled safely.
- The current project state should be preserved.
- The user can inspect completed operations.

Resume continues from the latest valid checkpoint.

## 17.6 Stop

Stopping AI Creation must prevent further operations
from being applied to the project.

Already completed changes remain available.

The user can review, undo or retain them.

## 17.7 Live Creation Acceptance

A live AI session is successful only when:

- The AI has executed genuine project operations.
- The canvas reflects those operations.
- The action timeline records them.
- The user can inspect the results.
- Changes remain editable.
- Undo and recovery work.
- User changes are protected.

---

# 18. AI Action Timeline

The AI Action Timeline records the sequence of
operations performed by Doku during creative work.

It is an important transparency and recovery feature.

## 18.1 Timeline Information

Each action should record:

- Action ID.
- Project ID.
- Operation type.
- Target object or document section.
- Description.
- Timestamp.
- Execution status.
- Before-state reference where available.
- After-state reference where available.
- AI task reference.
- Reversibility status.

## 18.2 Timeline Interface

Example:

AI ACTION TIMELINE

12:01  Created document structure       Completed
12:02  Added title                      Completed
12:03  Applied heading styles           Completed
12:04  Inserted image                   Completed
12:05  Adjusted page spacing            Completed
12:06  Generated footer                 Pending

Selecting an action should reveal its details.

## 18.3 Timeline Controls

Users may:

- Inspect an action.
- Undo an action.
- Undo a group of related actions.
- Retry a failed action.
- Review a change.
- Accept a proposed change.
- Reject a proposed change.

## 18.4 Reversibility

Reversing an action should restore the appropriate
previous state without unnecessarily reversing
unrelated subsequent work.

Where dependencies exist, Doku must explain the
consequences before applying a reversal.

## 18.5 Timeline and Audit Separation

The Creative Action Timeline is not a replacement
for the Doku security audit system.

The Creative Timeline records project operations.

The security audit system records security-relevant
events and authorised actions.

Both may reference the same operation ID.

---

# 19. Creative Review and Approval

Creative projects may require review before publication,
printing or external distribution.

## 19.1 Review Workspace

The Review workspace should provide:

- Full project preview.
- Page-by-page inspection.
- Comments.
- Revision requests.
- Approval status.
- Version comparison.
- Export preview.

## 19.2 Review Statuses

- Draft.
- Submitted for Review.
- Changes Requested.
- Approved.
- Rejected.
- Withdrawn.

## 19.3 Comments

Comments may be attached to:

- Entire project.
- Page.
- Text selection.
- Design object.
- Image.

Comments should identify:

- Author.
- Timestamp.
- Comment content.
- Associated project version.

## 19.4 Approval

Approval authority must be determined by
Doku Authority.

A project owner must not automatically have
authority to approve a restricted business publication.

---

# 20. Export and Publishing Centre

The Export Centre prepares creative projects
for external use.

## 20.1 Supported V1 Exports

- PDF.
- PNG.
- JPEG.
- DOCX where supported.
- PPTX where supported.
- SVG for supported vector content.

Not every format is available for every project type.

## 20.2 Export Settings

Depending on the format:

- Page range.
- Image quality.
- Resolution.
- Dimensions.
- Orientation.
- Background.
- Compression.
- Font handling.
- Bleed settings where supported.
- Colour profile where supported.

## 20.3 Print Preparation

For print-oriented projects, Doku should provide:

- Page size.
- Orientation.
- Page count.
- Margins.
- Print resolution checks.
- Image quality warnings.
- Font availability warnings.
- Export preview.

The Export Centre should integrate with the
Doku Printing Centre.

A user should be able to send an approved
print-ready file into a Printing Centre job.

## 20.4 Export Validation

Doku should check for:

- Missing assets.
- Unsupported fonts.
- Content outside page boundaries.
- Low-resolution images.
- Unexpected blank pages.
- Unsupported objects.
- Export compatibility issues.

Warnings should distinguish between:

- Error.
- Warning.
- Informational message.

## 20.5 Publishing Integration

Creative Studio should integrate with Marketing Centre
for approved marketing content.

It may provide content for:

- Business website.
- Product catalogue.
- Campaign materials.
- Social media.
- Promotional publications.

Publishing remains subject to the appropriate
business authority and external provider configuration.

---

# 21. Integration with Other Doku Centres

Creative Studio must function as part of the
unified Doku environment.

## 21.1 Printing Centre

Integration:

- Send project to print.
- Prepare print-ready PDF.
- Transfer customer-approved files.
- Link exported files to print jobs.
- Receive print preparation warnings.

## 21.2 Marketing Centre

Integration:

- Create campaign graphics.
- Prepare promotional documents.
- Access brand assets.
- Produce website content.
- Prepare product images.
- Send approved assets to campaigns.

## 21.3 Customer Centre

Integration:

- Access authorised customer-provided content.
- Associate creative projects with customer orders.
- Store customer-approved design versions.
- Track revision requests.

## 21.4 Business Profile and Brand Library

Integration:

- Business logos.
- Brand colours.
- Business information.
- Approved templates.
- Brand typography.

## 21.5 Document and File Management

Integration:

- Open supported files.
- Save projects.
- Manage project assets.
- Import documents.
- Export files.
- Archive completed projects.

## 21.6 Doku Intelligence Platform

Integration:

- Model routing.
- AI orchestration.
- Image generation.
- Document understanding.
- Creative task management.
- AI usage monitoring.
- Privacy controls.

---

# 22. Creative Settings

The Creative Settings workspace controls user and
organisation creative preferences.

## 22.1 General Settings

- Default workspace.
- Default project location.
- Default page size.
- Default units.
- Default export format.
- Auto-save preferences.
- Recovery settings.

## 22.2 Appearance

- Canvas background.
- Interface theme.
- Workspace layout.
- Panel visibility.
- Zoom behaviour.

## 22.3 AI Settings

- Default AI mode.
- AI operation confirmation preferences.
- Creative model preferences where available.
- Generation quality.
- Local or cloud processing preferences.
- Data-sharing permissions.
- AI activity visibility.

Consequential actions and sensitive data transfers
must still follow Doku Authority and Privacy Gateway.

## 22.4 Organisation Settings

Authorised administrators may configure:

- Shared templates.
- Brand assets.
- Approved fonts.
- Shared project folders.
- Project review policies.
- Export restrictions.
- Retention rules.

---

# 23. Proposed Backend API Specification

The following endpoints are conceptual.

## 23.1 Projects

GET /api/v1/creative/projects/

POST /api/v1/creative/projects/

GET /api/v1/creative/projects/{project_id}/

PATCH /api/v1/creative/projects/{project_id}/

POST /api/v1/creative/projects/{project_id}/archive/

GET /api/v1/creative/projects/{project_id}/versions/

POST /api/v1/creative/projects/{project_id}/restore-version/

## 23.2 Project Content

GET /api/v1/creative/projects/{project_id}/content/

PUT /api/v1/creative/projects/{project_id}/content/

POST /api/v1/creative/projects/{project_id}/operations/

POST /api/v1/creative/projects/{project_id}/undo/

POST /api/v1/creative/projects/{project_id}/redo/

## 23.3 Assets

GET /api/v1/creative/assets/

POST /api/v1/creative/assets/

GET /api/v1/creative/assets/{asset_id}/

PATCH /api/v1/creative/assets/{asset_id}/

POST /api/v1/creative/assets/{asset_id}/archive/

## 23.4 Templates

GET /api/v1/creative/templates/

GET /api/v1/creative/templates/{template_id}/

POST /api/v1/creative/templates/

## 23.5 AI Creative Sessions

POST /api/v1/creative/ai-sessions/

GET /api/v1/creative/ai-sessions/{session_id}/

POST /api/v1/creative/ai-sessions/{session_id}/pause/

POST /api/v1/creative/ai-sessions/{session_id}/resume/

POST /api/v1/creative/ai-sessions/{session_id}/stop/

## 23.6 AI Action Timeline

GET /api/v1/creative/projects/{project_id}/timeline/

GET /api/v1/creative/actions/{action_id}/

POST /api/v1/creative/actions/{action_id}/undo/

POST /api/v1/creative/actions/{action_id}/accept/

POST /api/v1/creative/actions/{action_id}/reject/

## 23.7 Export

POST /api/v1/creative/projects/{project_id}/export/

GET /api/v1/creative/exports/{export_id}/

## 23.8 Review

POST /api/v1/creative/projects/{project_id}/submit-review/

GET /api/v1/creative/projects/{project_id}/reviews/

POST /api/v1/creative/reviews/{review_id}/approve/

POST /api/v1/creative/reviews/{review_id}/request-changes/

All project mutations must be validated by the backend.

The API must support project version checks,
idempotency and operation tracking.

---

# 24. KivyMD Component Architecture

Suggested package structure:

doku/
└── components/
    └── creative_studio/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── navigation/
        │   ├── creative_navigation.py
        │   └── project_navigation.py
        │
        ├── command_bar/
        │   └── creative_command_bar.py
        │
        ├── home/
        │   ├── creative_home.py
        │   ├── recent_projects.py
        │   └── project_creation.py
        │
        ├── projects/
        │   ├── project_manager.py
        │   ├── project_details.py
        │   ├── project_versions.py
        │   └── project_recovery.py
        │
        ├── document/
        │   ├── document_workspace.py
        │   ├── document_canvas.py
        │   ├── document_outline.py
        │   ├── page_manager.py
        │   ├── text_editor.py
        │   └── document_formatting.py
        │
        ├── graphic_design/
        │   ├── design_workspace.py
        │   ├── design_canvas.py
        │   ├── artboard_manager.py
        │   ├── object_tools.py
        │   ├── layer_manager.py
        │   └── design_properties.py
        │
        ├── photo_editing/
        │   ├── photo_workspace.py
        │   ├── image_canvas.py
        │   ├── crop_tools.py
        │   ├── image_adjustments.py
        │   └── image_history.py
        │
        ├── presentation/
        │   ├── presentation_workspace.py
        │   ├── slide_manager.py
        │   ├── slide_canvas.py
        │   └── speaker_notes.py
        │
        ├── assets/
        │   ├── asset_library.py
        │   ├── asset_browser.py
        │   ├── asset_details.py
        │   └── asset_upload.py
        │
        ├── brand/
        │   ├── brand_library.py
        │   ├── brand_profiles.py
        │   └── brand_assets.py
        │
        ├── ai/
        │   ├── creative_assistant.py
        │   ├── ai_creation_mode.py
        │   ├── manual_mode.py
        │   ├── live_creation.py
        │   ├── ai_action_timeline.py
        │   ├── operation_controller.py
        │   └── creative_review.py
        │
        ├── export/
        │   ├── export_centre.py
        │   ├── export_settings.py
        │   └── export_validation.py
        │
        ├── services/
        │   ├── creative_api.py
        │   ├── project_service.py
        │   ├── asset_service.py
        │   ├── export_service.py
        │   └── ai_session_service.py
        │
        ├── state/
        │   ├── creative_state.py
        │   ├── project_state.py
        │   └── canvas_state.py
        │
        └── tests/
            ├── test_projects.py
            ├── test_document_editing.py
            ├── test_design_operations.py
            ├── test_asset_management.py
            ├── test_ai_operations.py
            ├── test_timeline.py
            ├── test_undo_redo.py
            └── test_export.py

The package structure is a proposed organisation
of the desktop component.

The underlying document and design models should
be separated from KivyMD presentation widgets.

---

# 25. Creative Data Model and Integrity

Creative Studio must preserve editable project content.

## 25.1 Project Representation

A project should contain structured content rather
than relying exclusively on flattened image or PDF files.

Examples:

Document:
- Pages.
- Sections.
- Paragraphs.
- Text runs.
- Tables.
- Images.
- Styles.

Graphic Design:
- Artboards.
- Objects.
- Layers.
- Text.
- Shapes.
- Images.
- Transformations.
- Styles.

Presentation:
- Slides.
- Slide objects.
- Text.
- Images.
- Layouts.
- Notes.

## 25.2 Stable Object Identity

Creative objects should have stable identifiers.

This allows:

- AI to target selected objects.
- Users to edit objects.
- Undo and redo.
- Timeline references.
- Version comparison.
- Conflict detection.

## 25.3 Project Version Integrity

Every meaningful project mutation should update
the project version.

AI operations must identify the version on which
they were planned.

If the project changes before execution, the operation
must validate whether it remains safe to apply.

## 25.4 File Storage

Project metadata and business records belong
in the Doku data layer.

Large binary assets should use the approved
file storage abstraction.

The desktop application must not directly bypass
backend security controls.

## 25.5 Recovery

The system should maintain recovery checkpoints
and preserve the original source assets.

Destructive transformations should be avoided
where practical.

---

# 26. Performance and Rendering Requirements

Creative Studio may handle large documents and
high-resolution images.

The interface should avoid blocking the main UI thread.

Recommended implementation principles:

- Background document processing.
- Background image processing.
- Incremental rendering.
- Canvas viewport optimisation.
- Thumbnail caching.
- Lazy loading of project assets.
- Bounded memory usage.
- Progress indicators for long operations.
- Cancellation support.
- Recovery checkpoints.

Large image processing and AI generation should
not freeze the desktop interface.

The selected rendering and document engines must
be evaluated through practical prototypes.

KivyMD provides the interface layer; specialised
document and image engines may be integrated
behind controlled service interfaces.

---

# 27. Offline Behaviour

Creative Studio should support local creative work
without requiring continuous internet access.

## 27.1 Offline Capabilities

Where implemented:

- Open local projects.
- Edit documents.
- Edit existing designs.
- Save project changes locally.
- Use locally available assets.
- Export supported formats.
- Review existing project history.

## 27.2 AI Offline Behaviour

Local AI capabilities depend on installed models
and available hardware.

If a required cloud model is unavailable, Doku
must communicate this clearly.

The assistant must not pretend that a cloud operation
has succeeded while offline.

## 27.3 Synchronisation

The system must manage:

- Project versions.
- Asset changes.
- Pending exports.
- AI action history.
- Sync conflicts.

Conflicting project edits must not silently overwrite
one another.

---

# 28. Security, Privacy and Intellectual Property

Creative Studio must follow Doku security and
data governance principles.

Requirements:

- Project ownership.
- Permission-controlled sharing.
- Secure asset storage.
- Access-controlled business templates.
- Restricted project exports.
- Auditable sharing changes.
- Approved AI data transfers.
- Privacy Gateway enforcement.
- Clear generated-content provenance where available.

## 28.1 Business Data Privacy

Private business documents must not be transferred
to external AI providers without appropriate
authorisation and data-handling controls.

The user should be informed when a task requires
external processing.

## 28.2 Intellectual Property

Doku should preserve:

- User-created project content.
- Original source files.
- Uploaded assets.
- Project versions.
- Asset provenance.
- Available provider licence information.

Third-party assets and fonts must follow their
respective licences.

DokuAI must not promise unrestricted ownership
or commercial rights for generated assets unless
the applicable provider terms support that claim.

## 28.3 Shared Projects

Sharing must support:

- Viewer.
- Commenter.
- Editor.
- Reviewer.
- Approver.

These are proposed project-level roles.

They do not replace Doku Authority permissions.

---

# 29. V1 Implementation Scope

Creative Studio V1 must focus on practical,
reliable creative production.

## 29.1 Included in V1

1. Creative Home.
2. Project creation.
3. Project management.
4. Basic document production.
5. Text editing and formatting.
6. Document templates.
7. Basic graphic design.
8. Text, image and shape objects.
9. Basic layer management.
10. Basic image editing.
11. PDF export.
12. PNG and JPEG export.
13. Basic asset library.
14. Business brand assets.
15. Basic AI writing assistance.
16. AI-assisted design generation.
17. AI image generation through an approved provider.
18. Basic AI Creation Mode.
19. Manual Creative Mode.
20. Project undo and redo.
21. Basic AI Action Timeline.
22. Local project saving.
23. Recovery and version history.
24. Printing Centre integration.

## 29.2 V1 Live AI Creation

The architecture should support genuine live AI operations.

The initial implementation may limit the number
of supported operations.

A practical first implementation should demonstrate:

- AI creates a document structure.
- AI inserts and formats text.
- AI creates or places visual objects.
- Operations appear in the timeline.
- Users can pause or stop.
- Users can undo supported operations.
- The resulting project remains editable.

The system must not advertise unsupported
operations as implemented.

## 29.3 Deferred Beyond V1

- Advanced vector editing.
- Professional photo editing suite.
- Advanced colour separation.
- Complex prepress.
- Video editing.
- Animation.
- 3D design.
- Advanced desktop publishing.
- Advanced collaborative real-time editing.
- Full creative marketplace.
- Advanced creative workflow automation.
- Large-scale AI creative agent teams.

---

# 30. Acceptance Criteria

Creative Studio V1 is acceptable when:

1. Users can create creative projects.
2. Users can open and edit supported projects.
3. Document Production supports basic text editing.
4. Graphic Design supports text, images and shapes.
5. Users can select and manipulate objects.
6. Users can manage basic layers.
7. Users can access approved brand assets.
8. Users can import and manage creative assets.
9. Users can export supported formats.
10. Users can send supported files to Printing Centre.
11. AI assistance operates within project context.
12. Manual and AI modes share the same project.
13. AI operations are recorded in the Action Timeline.
14. Supported AI operations can be undone.
15. Users can pause or stop AI creation.
16. AI-generated content remains editable.
17. Project recovery is available.
18. Project versions are preserved.
19. Offline behaviour is clearly communicated.
20. AI data transfers follow privacy controls.
21. The UI remains responsive during background work.
22. Automated tests cover important creative operations.

---

# 31. Proposed UI and Architecture Decisions

The following decisions are proposed for formal review.
They are not considered accepted until explicitly approved.

| ID | Proposed Decision |
|---|---|
| CST-001 | Creative Studio is the unified creative production environment within Doku. |
| CST-002 | Creative Studio provides specialised workspaces behind one consistent interface. |
| CST-003 | Document Production is a core V1 workspace. |
| CST-004 | Basic Graphic Design is a core V1 workspace. |
| CST-005 | Basic Photo Editing is included in V1. |
| CST-006 | Advanced Vector Design is deferred beyond V1. |
| CST-007 | AI Creation Mode and Manual Creative Mode are distinct interaction modes. |
| CST-008 | Both creative modes operate on the same underlying project. |
| CST-009 | Live AI Creation must execute genuine editable project operations. |
| CST-010 | The AI Action Timeline records creative operations. |
| CST-011 | Supported AI operations must be reversible. |
| CST-012 | Users may intervene during AI creative sessions. |
| CST-013 | User modifications must not be silently overwritten by AI operations. |
| CST-014 | Creative projects use structured editable representations where practical. |
| CST-015 | Project and asset storage use approved Doku data services. |
| CST-016 | Creative Studio integrates with Printing Centre. |
| CST-017 | Creative Studio integrates with Marketing Centre. |
| CST-018 | Business Brand Library assets are reusable across creative workspaces. |
| CST-019 | AI model selection and orchestration remain responsibilities of DIP. |
| CST-020 | External AI processing follows Doku Privacy Gateway controls. |
| CST-021 | Advanced video, animation and 3D production are deferred. |
| CST-022 | Creative panels support Doku Workspace Manager operations. |

---

# 32. Final Design Position

Doku Creative Studio is intended to make creative
production a native part of the Doku environment.

It should support beginners who need help creating
professional documents and designs, while providing
a foundation for more advanced creative workflows.

Its most important differentiator is the integration
of genuine AI-assisted creative work with direct
human editing and control.

The user should never feel that they are merely
watching an AI generate a finished picture or document.

They should be able to observe, inspect, interrupt,
edit and guide the actual creative process.

The Creative Studio must remain:

- Unified.
- Editable.
- Intelligent.
- Reversible.
- Transparent.
- Extensible.
- User-controlled.
- Integrated with the wider Doku ecosystem.

**The defining principle:**

Doku Creative Studio should not simply generate
creative content for people.

It should give people an intelligent environment
in which they can create, collaborate, refine
and produce professional work.
```

## **Next UI specification**

`DOKU_V1_MARKETING_CENTRE_UI_SPECIFICATION.md`

This will define Marketing Intelligence, Business Online Presence, Presence Studio, website management, campaigns, marketing content, customer engagement, analytics and integration with Creative Studio.