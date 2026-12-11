from app.modules.avatar.base import AvatarProvider


class BeyondPresenceProvider(AvatarProvider):
    """Replaceable adapter; no provider call is made until API access is configured."""

    def create_session(self, consent: bool) -> dict:
        if not consent:
            return {"available": False, "reason": "Explicit consent is required"}
        return {
            "available": False,
            "reason": "Beyond Presence API access and workflow are not configured",
            "fallback": "text",
        }
