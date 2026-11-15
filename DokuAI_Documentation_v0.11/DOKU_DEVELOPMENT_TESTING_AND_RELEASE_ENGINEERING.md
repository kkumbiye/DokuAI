# Doku Development, Testing & Release Engineering

## 1. Engineering Foundations

Doku development uses:

- Git source control.
- Documented branching practices.
- Code review.
- Separate development, testing and production environments.
- Reproducible dependencies.
- Configuration separated from source code.

## 2. Testing Strategy

### Unit Testing
Tests individual functions and business rules.

### Integration Testing
Tests communication between services and modules.

### API Contract Testing
Verifies API compatibility and expected behaviour.

### Permission Testing
Verifies access and authority restrictions.

### Workflow Testing
Tests complete business processes.

### Component Testing
Tests component installation, execution, isolation and recovery.

### Security Testing
Tests authentication, authorisation, data isolation and dependency security.

### Performance Testing
Tests responsiveness and workload capacity.

### Recovery Testing
Tests backup restoration and disaster recovery.

### User Acceptance Testing
Tests real business workflows with actual users.

## 3. CI/CD

Automate:

- Code quality checks.
- Automated tests.
- Build checks.
- Dependency review.
- Release packaging.

Production deployment requires controlled approval and migration planning.

## 4. Packaging

Evaluate maintained Python packaging solutions such as PyInstaller.

Each supported operating system requires separate packaging and testing.

Include dependency and licence notices.

## 5. Observability

Use:

- Structured logs.
- Health checks.
- Metrics.
- Trace identifiers.
- Error reporting.

Private business content and credentials must not be placed in ordinary telemetry or logs.

## 6. Release Management

Maintain versioning for:

- Doku application.
- APIs.
- Component SDK.
- Components.
- Database schemas.

Each release includes:

- Release notes.
- Known issues.
- Migration instructions.
- Recovery instructions.

## 7. Operational Readiness

A release is not production-ready until security controls, backup restoration, update recovery, device integration and user acceptance tests pass.