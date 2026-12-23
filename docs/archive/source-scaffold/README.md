# DokuAI - Doku Version 1

A universal intelligent business operating environment.

## Overview

Doku is a modular monolith platform combining a KivyMD desktop application with a Django backend, designed for business operations management.

## Technology Stack

- **Desktop**: Python, Kivy, KivyMD
- **Backend**: Python, Django, Django REST Framework
- **Database**: SQLite (development), PostgreSQL (production)
- **API**: REST/JSON
- **Architecture**: Modular monolith

## Repository Structure

```
source/
├── apps/
│   ├── desktop/          # KivyMD desktop application
│   ├── backend/          # Django backend application
│   └── local_services/   # Local system services
├── packages/
│   ├── doku_core/        # Core shared functionality
│   ├── doku_sdk/         # Component SDK
│   ├── doku_ui/          # Shared UI components
│   └── doku_shared/      # Shared utilities
├── tests/                # Cross-package integration tests
├── scripts/              # Development and maintenance scripts
├── deployment/           # Deployment and installer resources
├── tools/                # Developer utilities
└── docs/                 # Documentation
```

## Getting Started

See [Developer Setup Guide](docs/engineering/developer_setup.md) for detailed instructions.

## License

Proprietary - DokuAI