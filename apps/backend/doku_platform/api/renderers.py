"""Response envelope rendering.

Views return plain data. The renderer applies the Doku envelope so every
endpoint stays consistent without repeating wrapper code.
"""

import json

from rest_framework.renderers import JSONRenderer


class DokuJSONRenderer(JSONRenderer):
    def render(self, data, accepted_media_type=None, renderer_context=None):
        renderer_context = renderer_context or {}
        response = renderer_context.get("response")
        request = renderer_context.get("request")

        if response is not None and getattr(response, "doku_passthrough", False):
            return super().render(data, accepted_media_type, renderer_context)

        if response is not None and response.status_code == 204:
            return b""

        if isinstance(data, dict) and data.get("success") in (True, False):
            return super().render(data, accepted_media_type, renderer_context)

        request_id = getattr(request, "request_id", None) if request else None
        meta: dict = {}
        if request_id:
            meta["request_id"] = str(request_id)

        payload = data
        if isinstance(data, dict) and set(data.keys()) == {"results", "pagination"}:
            payload = data["results"]
            meta["pagination"] = data["pagination"]

        envelope = {"success": True, "data": payload, "meta": meta}
        return super().render(envelope, accepted_media_type, renderer_context)


class PassthroughJSONRenderer(JSONRenderer):
    """Renderer for binary or non-enveloped responses."""

    def render(self, data, accepted_media_type=None, renderer_context=None):
        if isinstance(data, (dict, list)):
            return json.dumps(data).encode("utf-8")
        if isinstance(data, bytes):
            return data
        return super().render(data, accepted_media_type, renderer_context)
