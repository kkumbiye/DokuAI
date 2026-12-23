# Doku Application & Client Architecture

## 1. Purpose

Defines the architecture of Doku's desktop, web and future mobile applications.

## 2. Desktop Application

KivyMD is the primary desktop interface technology.

The desktop client manages:

- Application presentation.
- Navigation.
- User interaction.
- Workspace presentation.
- Local notifications.
- User preferences.
- Component display.

It does not own authoritative business rules.

## 3. Backend Communication

The desktop application communicates with a local or remote Django backend through authenticated, versioned APIs.

Local deployments may communicate through loopback or secured local network interfaces.

## 4. Web Application

Doku Web uses the same backend services as the desktop application.

Django templates are a candidate for straightforward web interfaces.

A separate frontend may be introduced later if the product requires richer web interaction.

The desktop and web interfaces may have different layouts, but business logic and permissions remain authoritative in the backend.

## 5. Future Mobile Application

A mobile companion is a future client.

It should consume the same versioned APIs rather than introducing an independent business logic system.

Mobile development is not a prerequisite for the first desktop release.

## 6. Workspace Architecture

The desktop application supports the Doku Workspace Manager.

Workspace capabilities include:

- Docked components.
- Floating components.
- Detached components.
- Minimized components.
- Saved layouts.
- Session restoration.
- Multi-monitor arrangements.

Advanced workspace behaviour must be validated against actual Kivy windowing capabilities.

## 7. Cross-Platform Strategy

Windows is a likely first desktop target, subject to validation with the initial pilot business.

Linux server support is a candidate for local LAN deployments.

macOS support may follow when market demand and testing capacity justify it.

No operating system should be advertised as supported until packaging, UI behaviour, printing, scanning and device integration have been tested.