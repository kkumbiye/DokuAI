# Doku Component Developer Contract

**Version:** 0.5  
**Status:** Architectural specification

## 1. Purpose

The Doku Component Developer Contract defines the interfaces and obligations developers must follow when building Doku components.

It establishes a common development experience through the official Doku Component SDK.

## 2. Developer Requirements

Every component must:

- Have a unique identity.
- Provide a valid manifest.
- Declare capabilities.
- Declare permissions.
- Declare dependencies.
- Declare compatibility.
- Implement required lifecycle interfaces.
- Use approved platform APIs.
- Follow communication standards.
- Pass appropriate testing.
- Follow security requirements.

## 3. Component Lifecycle Contract

The component must support appropriate lifecycle operations:

- Registration.
- Initialisation.
- Ready.
- Activation.
- Suspension.
- Resumption.
- Shutdown.

Illustrative interface:

    class DokuComponent:

        def on_register(self, context):
            pass

        def on_start(self, context):
            pass

        def on_ready(self, context):
            pass

        def on_activate(self, context):
            pass

        def on_suspend(self, context):
            pass

        def on_resume(self, context):
            pass

        def on_stop(self, context):
            pass

This is a conceptual example, not a final SDK implementation.

## 4. Manifest Contract

Every component declares:

- Identity.
- Publisher.
- Version.
- Dependencies.
- Compatibility.
- Execution model.
- Deployment requirements.
- Capabilities.
- Permissions.
- Interface support.
- Intelligence requirements.

## 5. Interface Contract

Supported interface categories:

- KivyMD desktop.
- Django-compatible web.
- Headless.

Interface adapters provide consistent integration with Doku.

## 6. Workspace Contract

Components declare supported workspace capabilities.

Examples:

- Dock.
- Float.
- Detach.
- Resize.
- Minimise.
- Restore.
- Multiple instances.

Workspace Manager remains responsible for placement and window management.

## 7. Data Contract

Components use approved Data Access APIs.

Direct unrestricted access to authoritative business databases is prohibited.

Sensitive operations require appropriate permissions.

## 8. Communication Contract

Components use DCCS mechanisms:

- Request/Response.
- Event Communication.
- Command Communication.
- Data Subscription.
- Workflow Communication.
- Intelligence Communication.

## 9. Permission Contract

Components must declare required permissions.

Runtime enforcement must validate the component, user, business policy and requested action.

## 10. Intelligence Contract

AI access must use the official Doku Intelligence API.

AI processing must respect privacy, hosting and provider restrictions.

## 11. Workflow Contract

Components may submit tasks, report progress, create checkpoints and request approvals through approved workflow interfaces.

## 12. Notification Contract

Components use the unified Notification API.

## 13. Testing Contract

Components must undergo appropriate:

- Manifest tests.
- API tests.
- Permission tests.
- Runtime tests.
- Security tests.

Testing must use an isolated environment.

## 14. SDK Compatibility

The SDK uses independent semantic versioning.

Components must declare supported SDK versions.

DokuAI provides compatibility guidance, API deprecation notices and migration documentation.