"""Server-side idle-lock enforcement for the local browser client.

When the configured idle period elapses, the session is marked locked and
application URLs redirect to the AUTH-02 lock screen. The lock is enforced on
the server so business screens and form actions never run while locked.
"""

import time
from urllib.parse import urlencode

from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse

from web.session import SESSION_ACTIVITY_KEY, SESSION_LOCKED_KEY


class SessionLockMiddleware:
    """Lock idle authenticated sessions before application screens render."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            idle_seconds = max(0, int(getattr(settings, "DOKU_SESSION_IDLE_LOCK_SECONDS", 0) or 0))
            now = time.time()
            locked = bool(request.session.get(SESSION_LOCKED_KEY, False))

            if not locked and idle_seconds > 0:
                last_activity = request.session.get(SESSION_ACTIVITY_KEY)
                if last_activity is not None and now - float(last_activity) > idle_seconds:
                    locked = True
                    request.session[SESSION_LOCKED_KEY] = True

            if locked:
                if request.path.startswith("/app/"):
                    query = urlencode({"next": request.get_full_path()}, safe="/")
                    return redirect(f"{reverse('web:lock')}?{query}")
            else:
                request.session[SESSION_ACTIVITY_KEY] = now

        return self.get_response(request)
