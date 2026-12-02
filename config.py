"""Configuration helpers and application constants for LocalLift AI."""

from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv(override=False)

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"

SUPPORTED_LANGUAGES = [
    "English",
    "Spanish",
    "French",
    "German",
    "Portuguese",
    "Hindi",
    "Italian",
    "Dutch",
]

BRAND_TONES = [
    "Warm & Friendly",
    "Professional & Trustworthy",
    "Playful & Energetic",
    "Luxury & Refined",
    "Bold & Direct",
    "Community-Focused",
]

CAMPAIGN_OBJECTIVES = [
    "Promote Seasonal Offer",
    "Increase Local Foot Traffic",
    "Launch New Product or Service",
    "Drive Direct Orders / Bookings",
    "Build Brand Awareness",
    "Re-engage Past Customers",
]

INQUIRY_TYPES = [
    "Enquiry",
    "Complaint",
    "Product Question",
    "Order Question",
]

PLAN_GOALS = [
    "Balanced Growth (Awareness + Sales)",
    "Weekend Offer & Foot Traffic Push",
    "New Product / Service Launch Week",
    "Customer Trust & Behind-the-Scenes",
    "Community Engagement & Repeat Visits",
]


@dataclass(frozen=True)
class ConfigStatus:
    """Snapshot of the runtime AI configuration."""

    api_key_configured: bool
    model_name: str


def get_gemini_api_key() -> str:
    """Return the configured Gemini API key from the environment, or empty string."""
    return os.getenv("GEMINI_API_KEY", "").strip()


def get_gemini_model() -> str:
    """Return the configured Gemini model name, falling back to a sensible default."""
    model = os.getenv("GEMINI_MODEL", "").strip()
    return model or DEFAULT_GEMINI_MODEL


def is_api_configured() -> bool:
    """Return True if a non-empty GEMINI_API_KEY is present in the environment."""
    return bool(get_gemini_api_key())


def get_config_status() -> ConfigStatus:
    """Return current configuration status without exposing secret values."""
    return ConfigStatus(
        api_key_configured=is_api_configured(),
        model_name=get_gemini_model(),
    )
