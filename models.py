"""Pydantic data models for LocalLift AI requests and structured Gemini outputs."""

from __future__ import annotations

from pydantic import BaseModel, Field


class BusinessProfile(BaseModel):
    """Represents the active local business profile used across AI workflows."""

    business_name: str = Field(..., min_length=1, description="Name of the business.")
    category: str = Field(..., min_length=1, description="Business category or niche.")
    description: str = Field(..., min_length=1, description="Short description of products or services.")
    target_audience: str = Field(..., min_length=1, description="Primary customers or audience.")
    location: str = Field(..., min_length=1, description="City, neighborhood, or service area.")
    preferred_language: str = Field(default="English", description="Language for generated content.")
    brand_tone: str = Field(default="Warm & Friendly", description="Desired brand voice and tone.")


class MarketingRequest(BaseModel):
    """Input payload for generating multi-channel marketing assets."""

    product_or_service: str = Field(..., min_length=1, description="Featured product or service.")
    price: str = Field(default="", description="Optional price or pricing tier.")
    promotional_offer: str = Field(default="", description="Optional discount, bundle, or limited-time deal.")
    campaign_objective: str = Field(
        default="Promote Seasonal Offer",
        description="Primary goal of this marketing campaign.",
    )


class MarketingPack(BaseModel):
    """Structured multi-channel marketing copy returned by Gemini."""

    instagram_caption: str = Field(description="Engaging Instagram caption tailored to the business tone.")
    whatsapp_message: str = Field(description="Concise, high-converting WhatsApp broadcast or DM message.")
    google_business_post: str = Field(description="Clear, local-SEO-friendly Google Business Profile update.")
    hashtags: list[str] = Field(description="6 to 10 relevant local and niche hashtags starting with #.")
    cta_suggestions: list[str] = Field(description="3 to 5 clear call-to-action phrases.")


class CustomerReplyRequest(BaseModel):
    """Input payload for drafting a safe, grounded customer support reply."""

    customer_message: str = Field(..., min_length=1, description="Raw message from the customer.")
    inquiry_type: str = Field(
        default="Enquiry",
        description="Category: Enquiry, Complaint, Product Question, or Order Question.",
    )
    known_policies_or_context: str = Field(
        default="",
        description="Optional verified store hours, policies, or order notes provided by the user.",
    )


class CustomerReplyResult(BaseModel):
    """Structured customer reply and verification checklist returned by Gemini."""

    reply_message: str = Field(
        description="Polite, professional, context-aware customer response without fabricated policies or order details."
    )
    detected_intent: str = Field(description="Brief 1-sentence summary of what the customer needs.")
    tone_used: str = Field(description="Short label describing the tone applied in the reply.")
    missing_details_to_verify: list[str] = Field(
        description="Checklist of any order numbers, policies, stock, or booking facts the owner should confirm before sending."
    )


class ContentDay(BaseModel):
    """Single day entry in the 7-day content calendar."""

    day: str = Field(description="Day label such as 'Day 1 - Monday'.")
    topic: str = Field(description="Focused content topic for the day.")
    content_type: str = Field(description="Format such as Reel, Carousel, Story, WhatsApp Broadcast, or GBP Update.")
    caption: str = Field(description="Ready-to-post caption in the business's preferred language and tone.")
    call_to_action: str = Field(description="Specific CTA for that day's post.")


class ContentPlan(BaseModel):
    """Structured 7-day marketing content calendar returned by Gemini."""

    weekly_theme: str = Field(description="Cohesive overarching theme for the 7-day plan.")
    days: list[ContentDay] = Field(description="Exactly 7 daily content items ordered Day 1 through Day 7.")
