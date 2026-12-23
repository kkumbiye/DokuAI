# DOKU V1 LOCALISATION, INTERNATIONALISATION AND REGIONAL CONFIGURATION SPECIFICATION

Version: 1.0
Product: Doku
Company: DokuAI
Status: Proposed V1 Engineering Baseline

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# 1. PURPOSE

This document defines how Doku supports businesses operating in different countries, regions, languages and commercial environments.

Doku is intended to become a universal business operating environment rather than software designed for only one country or industry.

It must therefore support different:

- Languages.
- Currencies.
- Date formats.
- Time formats.
- Time zones.
- Number formats.
- Measurement systems.
- Tax systems.
- Financial conventions.
- Address formats.
- Business registration systems.
- Invoicing requirements.
- Payment methods.
- Legal and regulatory environments.
- Regional business practices.

The objective is to establish one Doku platform that can adapt to different regions without creating separate applications for each country.

This specification defines the architecture, configuration model, localisation standards, regional rules, V1 implementation scope and acceptance criteria.

Important distinction:

Internationalisation prepares Doku to support multiple languages and regions.

Localisation configures Doku to behave appropriately for a particular language, country or region.

Regional compliance requires additional research and verification of applicable local laws and regulations.

These three activities must not be treated as interchangeable.

---

# 2. FOUNDATIONAL PRINCIPLES

## 2.1 One Universal Application

Doku must remain one universal application.

Country-specific differences should be handled through configuration, regional rule packages and approved extensions rather than separate country-specific editions.

## 2.2 Regional Adaptability

A business must be able to configure Doku according to its operating environment.

For example, a business in Papua New Guinea and a business in Australia may use the same Doku application while having different:

- Currencies.
- Tax rules.
- Date formats.
- Address formats.
- Financial reporting requirements.
- Payment integrations.
- Business registration details.

## 2.3 Separation of Core Logic and Regional Rules

Core business logic must not be tightly coupled to one country's regulations.

For example, the sales engine should support configurable tax calculations rather than hard-coding one country's tax rate.

## 2.4 Accurate Financial Localisation

Currency formatting and tax calculations must be deterministic.

AI must not independently invent exchange rates, tax rates or statutory requirements.

## 2.5 User Choice

Users should be able to select their preferred interface language and supported presentation settings.

Business-level regional configuration must remain separate from personal user preferences.

## 2.6 Regional Compliance

DokuAI must not claim legal or tax compliance in a jurisdiction merely because a regional configuration is available.

Each regional package must undergo appropriate verification before being represented as suitable for regulated business use.

## 2.7 Extensibility

New countries, languages and regional configurations must be added without redesigning the platform.

---

# 3. INTERNATIONALISATION AND LOCALISATION ARCHITECTURE

## 3.1 Architecture Overview

Doku must use a layered regional architecture.

The proposed layers are:

1. Global Doku Core.
2. Internationalisation Framework.
3. Language and Translation System.
4. Regional Configuration Service.
5. Country Rule Packages.
6. Business-Specific Configuration.
7. User Presentation Preferences.

Each layer has a distinct responsibility.

## 3.2 Global Doku Core

The Global Doku Core contains business logic that should work consistently across regions.

Examples:
- Product management.
- Customer management.
- Inventory.
- Sales.
- Orders.
- Procurement.
- Printing.
- Business administration.
- User management.
- Workspace management.
- Component lifecycle.

The core must not assume that every business uses the same currency, tax structure or language.

## 3.3 Internationalisation Framework

The framework provides technical support for different languages and regional conventions.

Responsibilities:
- Translation loading.
- Locale identification.
- Date formatting.
- Number formatting.
- Currency presentation.
- Time-zone handling.
- Text direction.
- Character encoding.
- Font selection.
- Pluralisation.
- Regional preferences.

## 3.4 Regional Configuration Service

The Regional Configuration Service manages business-level regional settings.

It should support:
- Country.
- Region or province.
- Preferred language.
- Currency.
- Time zone.
- Measurement system.
- Date and number formats.
- Tax configuration.
- Address configuration.
- Financial settings.
- Regional provider availability.

## 3.5 Country Rule Packages

Country rule packages provide country-specific behaviour.

Examples:
- Tax configuration.
- Business registration fields.
- Invoice requirements.
- Local payment provider adapters.
- Financial reporting formats.
- Address conventions.
- Regulatory notices.

A country rule package must declare its version, scope, source and verification status.

## 3.6 User Presentation Preferences

Individual users may select:
- Interface language.
- Date display preference where supported.
- Time display preference.
- Number display preference.
- Accessibility preferences.
- Keyboard and input preferences.

Personal preferences must not silently change the underlying business's accounting or legal configuration.

---

# 4. LANGUAGE SUPPORT

## 4.1 Language Architecture

Doku must use a central translation system.

Application text should not be scattered as hard-coded strings throughout the codebase.

All user-facing text should be prepared for translation.

## 4.2 Translation Categories

Translation must cover:

- Navigation.
- Buttons.
- Forms.
- Dialogues.
- Notifications.
- Error messages.
- Reports.
- Receipts.
- Help documentation.
- Onboarding.
- AI interface messages.
- Accessibility labels.
- Component descriptions.

## 4.3 Language Identifiers

Doku should use recognised language identifiers where practical.

Examples:

- `en` — English.
- `en-PG` — English as used in Papua New Guinea.
- `en-AU` — Australian English.
- `en-GB` — British English.
- `fr` — French.
- `pt-BR` — Brazilian Portuguese.

Language identifiers should be stored consistently.

## 4.4 Translation Files

Translations should be stored separately from application logic.

The implementation may use established Python localisation tools and standard translation formats.

Translation files should support:
- Message identifiers.
- Context.
- Plural forms.
- Translator comments.
- Versioning.
- Missing translation detection.

## 4.5 Fallback Language

If a translation is unavailable, Doku should use a configured fallback language.

The fallback language must be clearly defined.

For example:

Preferred language: Tok Pisin  
Unavailable translation: English fallback

The application should not display missing translation identifiers to ordinary users.

## 4.6 Translation Quality

Machine translation may assist translation work, but critical business and legal terminology requires human review.

DokuAI should maintain a translation review process.

## 4.7 Initial Language Priorities

Initial language priorities should be:

1. English.
2. Tok Pisin.
3. Additional PNG languages based on demand and available translation resources.
4. Other international languages as the platform expands.

Tok Pisin support should be treated as an important localisation objective for the PNG market.

## 4.8 Language and Business Terminology

Different industries and regions may use different terminology for similar concepts.

For example, a business may prefer:
- Customer or client.
- Stock or inventory.
- Staff or employees.
- Cash register or till.
- Invoice or tax invoice.

Doku should support controlled terminology configuration where practical without changing the underlying business data model.

---

# 5. CURRENCY AND MONETARY LOCALISATION

## 5.1 Currency Support

Doku must support multiple currencies.

Currency configuration must use recognised currency codes, preferably ISO 4217 where applicable.

Examples:
- PGK — Papua New Guinean kina.
- AUD — Australian dollar.
- USD — United States dollar.
- EUR — Euro.
- NZD — New Zealand dollar.

## 5.2 Currency Storage

Money must be stored using appropriate decimal or fixed-precision representations.

Binary floating-point values must not be used as the authoritative representation of money.

## 5.3 Currency Precision

Doku must not assume every currency has two decimal places.

Currency precision must be defined through validated currency metadata.

## 5.4 Currency Presentation

Currency display should support:
- Currency symbol.
- Currency code.
- Symbol position.
- Decimal separator.
- Thousands separator.
- Negative amount format.
- Display precision.

Examples:

PGK 150.00  
K150.00  
AUD 150.00  
$150.00

The presentation format must not alter the stored monetary value.

## 5.5 Business Base Currency

Each business must have a defined base or reporting currency.

The base currency is used for:
- Financial reporting.
- Business performance.
- Accounting.
- Budgeting.
- Financial summaries.

Changing the base currency after transactions exist must require a controlled migration or accounting review.

## 5.6 Transaction Currency

Where multi-currency transactions are supported, each transaction must preserve:

- Original currency.
- Original amount.
- Exchange rate used.
- Exchange rate source.
- Exchange rate timestamp.
- Converted amount.
- Base currency.

Historical transactions must not be silently recalculated using current exchange rates.

## 5.7 Exchange Rates

Exchange rates may come from:
- Authorised financial providers.
- Manually entered rates.
- Approved central bank sources.
- Other verified providers.

Doku must identify the source and effective date.

AI-generated exchange rates must never be treated as authoritative.

## 5.8 V1 Scope

V1 should support one primary business currency.

Multi-currency support may be introduced incrementally, but the database and API architecture must avoid assumptions that make it impossible later.

---

# 6. DATE, TIME AND TIME-ZONE LOCALISATION

## 6.1 Date Formatting

Doku must support regional date formats.

Examples:

- DD/MM/YYYY
- MM/DD/YYYY
- YYYY-MM-DD

The displayed format may vary by user or business preference.

## 6.2 Internal Date Storage

Date and time values must use consistent internal representations.

Timestamps representing actual moments should be stored in UTC or another explicitly defined timezone-aware representation.

Business-local time must be used when interpreting operating schedules and local business dates.

## 6.3 Time Zones

Each business must have a configured time zone.

Branches may have their own local time zones in future multi-region deployments.

User display preferences may differ from business operating time.

## 6.4 Time-Zone Handling

Doku must correctly handle:
- Daylight saving changes.
- Local time conversion.
- Date boundaries.
- Scheduled tasks.
- Historical timestamps.
- Reporting periods.

## 6.5 Financial Dates

Financial periods must use the business's configured accounting calendar.

The system must not rely on the computer's current date as the sole source of financial period interpretation.

## 6.6 V1 PNG Configuration

The initial PNG regional configuration should support Papua New Guinea's applicable time-zone settings.

The configuration must be verified rather than hard-coded into application logic.

---

# 7. NUMBER AND MEASUREMENT LOCALISATION

## 7.1 Number Formatting

Doku should support regional number formats.

Examples:

1,234.56  
1.234,56  
1 234,56

The underlying numeric value must remain independent of display formatting.

## 7.2 Measurement Systems

Doku should support:
- Metric.
- Imperial.
- Configurable business-specific units.

Examples:
- Kilograms.
- Grams.
- Litres.
- Millilitres.
- Metres.
- Centimetres.
- Inches.
- Feet.

## 7.3 Product Units

Businesses must be able to define appropriate units for their products.

Examples:
- Piece.
- Packet.
- Box.
- Carton.
- Kilogram.
- Litre.
- Metre.
- Ream.
- Roll.

## 7.4 Unit Conversion

Where conversions are supported, conversion rules must be explicit and validated.

For example, converting a carton to individual units requires a defined quantity relationship.

The system must not assume that every product uses the same packaging configuration.

## 7.5 Inventory Integrity

Unit conversions must preserve inventory accuracy.

A unit conversion must not silently change the quantity or valuation of existing stock records.

---

# 8. ADDRESS AND CONTACT LOCALISATION

## 8.1 Address Structure

Doku must support flexible address fields rather than requiring one universal address format.

Possible fields include:
- Country.
- Province or state.
- District.
- City or town.
- Suburb or locality.
- Street.
- Building.
- Postal address.
- Postal code.
- Landmark.
- Additional instructions.

Not every country uses all these fields.

## 8.2 Papua New Guinea Address Support

The PNG configuration should allow practical address information such as:
- Province.
- District.
- Local Level Government.
- Ward.
- Village.
- Town.
- Suburb.
- Landmark.
- Postal address.

These fields should be configurable because local addressing practices vary.

## 8.3 Contact Information

Doku must support international telephone number formats.

Phone numbers should be stored in a consistent international representation where possible.

Display formatting may follow the user's or business's regional preferences.

## 8.4 Postal Codes

Postal codes must be optional where the country or locality does not use them.

Doku must not force users to enter fictional postal codes.

---

# 9. TAX AND REGULATORY LOCALISATION

## 9.1 General Principle

Tax rules must be implemented through configurable, versioned regional rule packages.

Tax logic must not be hard-coded into unrelated sales or finance components.

## 9.2 Tax Configuration

A regional tax package may define:
- Tax types.
- Tax rates.
- Tax-inclusive pricing.
- Tax-exclusive pricing.
- Exemptions.
- Zero-rated transactions.
- Reporting categories.
- Effective dates.
- Applicable product categories.
- Invoice requirements.

## 9.3 Effective Dates

Tax rates and rules may change over time.

Doku must preserve the tax rules applied to historical transactions.

A tax configuration change must not silently alter previously completed sales.

## 9.4 Tax Calculation

Tax calculations must be deterministic.

The system must:
- Use decimal arithmetic.
- Apply defined rounding rules.
- Preserve transaction-level tax information.
- Record the applicable rule version.
- Support review and reconciliation.

AI may explain tax information but must not invent statutory rates or calculate authoritative tax liabilities independently.

## 9.5 Tax Verification

Before a country package is represented as compliant, DokuAI must verify:
- Relevant legislation.
- Current tax authority guidance.
- Effective dates.
- Required records.
- Invoice rules.
- Reporting requirements.

## 9.6 Papua New Guinea

The initial PNG regional package must be researched against applicable Papua New Guinea requirements.

Potential areas for verification include:
- Tax registration requirements.
- Goods and services taxation.
- Tax invoices.
- Business registration.
- Record keeping.
- Financial reporting.
- Relevant tax authority requirements.

No specific rate or legal conclusion should be embedded without current authoritative verification.

## 9.7 Compliance Status

Each country package must have a visible verification status:

- Draft.
- Under Research.
- Under Legal Review.
- Verified for Defined Scope.
- Needs Update.
- Suspended.

The status must identify the scope and date of verification.

---

# 10. BUSINESS REGISTRATION AND LEGAL CONFIGURATION

## 10.1 Business Identity

Doku must support different legal and commercial identity fields.

Examples:
- Business name.
- Trading name.
- Legal entity name.
- Registration number.
- Tax identification number.
- Business address.
- Registered address.
- Contact details.

## 10.2 Country-Specific Fields

Regional packages may define additional fields required by a jurisdiction.

The core business model must remain flexible.

## 10.3 Multiple Legal Entities

Future versions must support multiple legal entities within one organisation.

Each legal entity may have:
- Separate registration details.
- Separate tax configuration.
- Separate financial records.
- Separate reporting requirements.
- Separate regional settings.

## 10.4 V1 Scope

V1 should support one primary business identity and the registration fields required by the initial pilot configuration.

---

# 11. FINANCIAL YEAR AND ACCOUNTING CONFIGURATION

## 11.1 Accounting Calendar

Doku must support configurable financial years.

A business may operate using:
- Calendar year.
- Alternative financial year.
- Custom reporting periods.

## 11.2 Accounting Periods

The Finance Centre must support:
- Period start.
- Period end.
- Period status.
- Closing status.
- Adjustment permissions.
- Historical reporting.

## 11.3 Period Locking

Closed financial periods must be protected from unauthorised modification.

Corrections must use approved accounting procedures.

## 11.4 Reporting Formats

Regional configurations may provide suitable financial report templates.

Reports must distinguish:
- Internal management reports.
- Statutory reports.
- Tax reports.
- Accounting statements.

A management report must not automatically be represented as a legally compliant statutory report.

---

# 12. INVOICE, RECEIPT AND DOCUMENT LOCALISATION

## 12.1 Document Templates

Doku Creative Studio and the Business Environment must support regional document templates.

Examples:
- Receipts.
- Invoices.
- Quotations.
- Purchase orders.
- Statements.
- Business letters.
- Reports.

## 12.2 Regional Formatting

Templates should support:
- Local currency.
- Local date formats.
- Business identity.
- Regional address fields.
- Appropriate language.
- Tax information where applicable.
- Local document conventions.

## 12.3 Tax Invoice Rules

Where required, country packages should define invoice-specific fields and formatting requirements.

These rules must be verified before being described as compliant.

## 12.4 Document Language

Businesses should be able to select the language used for customer-facing documents independently of the application interface language.

## 12.5 V1 Scope

V1 should support configurable English-language business documents and allow future translation and regional templates.

---

# 13. REGIONAL PAYMENT CONFIGURATION

## 13.1 Payment Methods

Payment methods must be configurable by business and region.

Examples:
- Cash.
- Bank transfer.
- Card.
- Mobile payment.
- QR payment.
- Payment provider.
- Customer credit.
- Other configured methods.

## 13.2 Provider Availability

Doku must not show a provider as available merely because an adapter exists.

Availability must be verified against:
- Country.
- Currency.
- Merchant eligibility.
- Provider account requirements.
- Technical access.
- Contractual restrictions.

## 13.3 Manual Payment Recording

Businesses must be able to record supported manual payment methods without requiring a digital payment integration.

## 13.4 Reconciliation

Payment records must preserve the method, amount, currency, date and relevant reference.

---

# 14. REGIONAL BUSINESS PRACTICES

## 14.1 Configurable Workflows

Doku must support regional and industry-specific workflow configuration without changing the underlying platform.

Examples:
- Purchase approval.
- Customer credit.
- Supplier payments.
- Printing job collection.
- Delivery workflows.
- Stock receiving.
- Employee scheduling.

## 14.2 Business Profile Independence

Regional configuration must work alongside Business Profiles.

A stationery and printing business in PNG should use the same business profile foundation as a similar business in another country.

The regional configuration supplies local conventions and rules.

## 14.3 Terminology

Business terminology may be configurable where appropriate.

However, terminology changes must not alter underlying permissions or financial meaning.

---

# 15. REGIONAL CONFIGURATION MANAGEMENT

## 15.1 Configuration Structure

Regional settings should be separated into:

1. Country defaults.
2. Regional or provincial settings.
3. Business settings.
4. Branch settings.
5. User preferences.

## 15.2 Configuration Precedence

Where settings conflict, the following precedence should generally apply:

1. Mandatory legal and security constraints.
2. Approved regional rules.
3. Business configuration.
4. Branch configuration.
5. User presentation preferences.

A user preference must never override a mandatory business accounting rule.

## 15.3 Configuration Versioning

Regional configurations must be versioned.

A configuration update should record:
- Version.
- Effective date.
- Change description.
- Source.
- Verification status.
- Approval.
- Compatibility.

## 15.4 Configuration Updates

Changes to tax, currency or financial settings must be controlled.

Doku must not silently apply a new regional rule to historical transactions.

## 15.5 Configuration Review

Administrators should be able to review regional configuration and identify outdated or unverified settings.

---

# 16. TECHNICAL IMPLEMENTATION

## 16.1 Database

The database must support:
- Country codes.
- Locale identifiers.
- Currency codes.
- Time-zone identifiers.
- Regional configuration versions.
- Tax rule versions.
- Business-level settings.
- User preferences.

## 16.2 API

The API must use explicit locale and regional context where required.

Regional settings should not be inferred solely from the desktop computer's operating system.

## 16.3 Desktop Application

The KivyMD application must support:
- Translation loading.
- Dynamic formatting.
- Regional configuration.
- Font selection.
- Text scaling.
- Localised documents.
- Fallback languages.

## 16.4 Backend

The Django backend must remain authoritative for:
- Financial calculations.
- Tax calculations.
- Currency conversions.
- Business date interpretation.
- Regional rule validation.
- Configuration permissions.

## 16.5 Regional Rule Engine

Regional rules should be implemented as controlled, versioned services or packages.

They must not be arbitrary executable code downloaded from untrusted sources.

## 16.6 Date and Currency Libraries

Doku should use established libraries and maintained standards for:
- Locale formatting.
- Time-zone handling.
- Currency metadata.
- Decimal arithmetic.
- Translation management.

Specific library versions must be selected and tested during development.

---

# 17. ACCESSIBILITY AND LANGUAGE INTERACTION

Localisation must work alongside accessibility.

Doku should consider:
- Fonts supporting required character sets.
- Text expansion after translation.
- Keyboard input.
- Screen reader labels.
- Text scaling.
- Right-to-left layouts where required.
- Clear error messages.
- Voice input and output language support.

A translated interface must not become unusable because text no longer fits the original layout.

---

# 18. AI AND REGIONAL INTELLIGENCE

## 18.1 Language Selection

Doku AI should identify and use the configured language where supported.

Users should be able to request another supported language.

## 18.2 Regional Context

AI may use approved regional configuration to explain:
- Currency presentation.
- Business terminology.
- Local document conventions.
- Configured business workflows.
- Regional settings.

## 18.3 Legal and Tax Limitations

AI must not present uncertain legal or tax information as verified advice.

It should:
- Identify the applicable regional package.
- Show its verification status.
- Distinguish general information from verified rules.
- Identify when professional advice is required.
- Avoid inventing rates or requirements.

## 18.4 Local Knowledge

Doku may support regional knowledge resources.

These must have:
- Sources.
- Review dates.
- Versioning.
- Verification status.
- Defined scope.

---

# 19. V1 IMPLEMENTATION SCOPE

## 19.1 Mandatory

V1 must support:
- One configured business country.
- One primary business currency.
- Configurable date and time formats.
- Configurable time zone.
- English interface.
- Currency-safe monetary storage.
- Configurable business address fields.
- Basic regional business identity fields.
- Regional configuration structure.
- Separation of regional settings from business logic.
- Versioned tax configuration architecture.
- Future translation support.

## 19.2 Recommended

- Tok Pisin translation foundation.
- Regional terminology configuration.
- Flexible receipt and invoice templates.
- Configurable financial year.
- Regional measurement settings.
- Regional payment method configuration.
- Regional configuration review screen.

## 19.3 Deferred

- Full multi-language interface.
- Multiple simultaneous regional tax packages.
- Advanced multi-currency accounting.
- Multi-country consolidated finance.
- Automated statutory reporting for multiple jurisdictions.
- Full right-to-left interface support.
- Large regional translation catalogue.
- Advanced country-specific compliance automation.

These capabilities may be delivered incrementally.

## 19.4 Initial PNG Configuration

The first regional configuration should target Papua New Guinea.

It should establish:
- Country identity.
- PGK currency.
- Appropriate time-zone configuration.
- English language.
- Future Tok Pisin support.
- Flexible PNG address fields.
- Business registration information.
- Configurable financial settings.
- Verified regional payment options.
- A framework for locally reviewed tax rules.

The actual legal and financial configuration must be verified before commercial use.

---

# 20. TESTING AND ACCEPTANCE CRITERIA

## 20.1 Language

- Translation files load correctly.
- Missing translations use the fallback language.
- Translated text does not break ordinary layouts.
- Critical messages are reviewed.
- Character encoding is preserved.

## 20.2 Currency

- Money uses decimal arithmetic.
- Currency precision is respected.
- Currency display does not change stored values.
- Historical transactions preserve original currency.
- Currency changes do not corrupt accounting records.

## 20.3 Date and Time

- Date formatting follows configuration.
- Time-zone conversion is correct.
- Business-local dates are preserved.
- Financial period boundaries are correct.
- Historical timestamps remain interpretable.

## 20.4 Regional Rules

- Tax rules use versioned configurations.
- Effective dates are enforced.
- Historical transactions preserve applied rules.
- Unverified configurations are not presented as legally compliant.
- Regional configuration changes require appropriate authority.

## 20.5 Address and Contact

- Different address structures can be represented.
- Postal codes are not universally mandatory.
- International phone numbers can be stored.
- Local address fields are configurable.

## 20.6 AI

- AI uses the selected language where supported.
- AI does not invent tax rates.
- AI identifies unverified regional information.
- AI respects the configured business region.
- AI does not override authoritative backend calculations.

## 20.7 Release Acceptance

V1 must not be released with:
- Incorrect monetary calculations.
- Uncontrolled regional tax changes.
- Incorrect business date interpretation.
- Corrupted character encoding.
- Hard-coded assumptions that prevent future localisation.
- Unverified claims of regional legal compliance.

---

# 21. IMPLEMENTATION ROADMAP

## Phase 1 — Internationalisation Foundation

- Establish translation architecture.
- Remove hard-coded user-facing strings.
- Establish locale identifiers.
- Implement fallback language.
- Establish date and number formatting.

## Phase 2 — Regional Configuration

- Implement country settings.
- Implement currency configuration.
- Implement time-zone configuration.
- Implement address configuration.
- Implement business regional settings.

## Phase 3 — PNG Regional Package

- Verify PNG business requirements.
- Define PNG regional configuration.
- Research financial and tax requirements.
- Validate local payment options.
- Prepare English and Tok Pisin translation foundations.

## Phase 4 — Business Document Localisation

- Localise receipts.
- Localise invoices.
- Localise quotations.
- Localise statements.
- Add regional document templates.

## Phase 5 — International Expansion

- Add additional languages.
- Add additional country packages.
- Introduce advanced currency support.
- Introduce additional regional integrations.
- Validate multi-country reporting.

---

# 22. GOVERNANCE AND DOCUMENTATION

DokuAI must maintain:

1. Supported Language Register.
2. Translation Register.
3. Regional Configuration Register.
4. Currency Metadata Register.
5. Time-Zone Configuration Register.
6. Regional Tax Rule Register.
7. Regional Compliance Review Register.
8. Regional Payment Provider Register.
9. Business Terminology Register.
10. Regional Document Template Register.
11. Country Package Version Register.
12. Localisation Testing Evidence.

Every regional package must identify its source material and verification status.

---

# 23. FINAL ARCHITECTURAL DECISIONS

| ID | Decision |
|---|---|
| LOC-001 | Doku remains one universal application. |
| LOC-002 | Internationalisation is part of the core architecture. |
| LOC-003 | Localisation is provided through configurable regional settings. |
| LOC-004 | Country-specific rules must be separated from global business logic. |
| LOC-005 | Each business must have a defined regional configuration. |
| LOC-006 | User language preferences must be separate from business settings. |
| LOC-007 | Translation files must be separated from application logic. |
| LOC-008 | English is the initial interface language. |
| LOC-009 | Tok Pisin is an important PNG localisation priority. |
| LOC-010 | Monetary values must use appropriate decimal representations. |
| LOC-011 | Historical transactions must preserve their original currency and applied rules. |
| LOC-012 | Business time-zone configuration must be explicit. |
| LOC-013 | Address fields must be flexible and region-aware. |
| LOC-014 | Tax rules must use versioned regional configurations. |
| LOC-015 | AI must not invent authoritative tax or exchange-rate information. |
| LOC-016 | Regional compliance claims require appropriate verification. |
| LOC-017 | Regional configuration updates must not silently alter historical transactions. |
| LOC-018 | V1 targets an initial PNG regional configuration. |
| LOC-019 | Additional countries must be added without creating separate Doku applications. |

---

# 24. DEFINITION OF DONE

The V1 localisation implementation is complete when:

- The application supports a configured business country.
- The primary business currency is configured.
- Monetary values are stored accurately.
- Date and time formats are configurable.
- Business time-zone handling is implemented.
- Address fields are flexible.
- Translation architecture is established.
- English is available throughout V1.
- The PNG regional configuration is established.
- Regional tax settings are separated from core business logic.
- Financial configuration changes are controlled.
- Historical records preserve their original regional context.
- Critical localisation tests pass.
- Legal and regulatory claims are appropriately verified.

---

# 25. CONCLUSION

Doku must be capable of operating across different countries without becoming a collection of disconnected national applications.

The Internationalisation Framework and Regional Configuration Service provide the foundation for this capability.

The same Doku platform should be able to support a stationery and printing business in Papua New Guinea, a retail business in Australia, a wholesale business in New Zealand or a larger organisation operating across multiple countries.

The application remains universal. Its regional behaviour changes through controlled configuration.

The guiding principle is:

One Doku platform, adaptable to the language, currency, business practices and verified requirements of every supported region.