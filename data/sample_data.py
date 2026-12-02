"""Realistic demo businesses and quick-test presets for hackathon demonstrations."""

from __future__ import annotations

from models import BusinessProfile

DEMO_BUSINESSES: dict[str, BusinessProfile] = {
    "Bloom & Hearth Bakery (Artisan Café)": BusinessProfile(
        business_name="Bloom & Hearth Bakery",
        category="Artisan Bakery & Neighborhood Café",
        description=(
            "Small-batch sourdough loaves, laminated seasonal pastries, custom celebration cakes, "
            "and locally roasted espresso drinks baked fresh every morning."
        ),
        target_audience="Neighborhood residents, remote coffee-shop regulars, and weekend brunch families",
        location="Portland, Oregon",
        preferred_language="English",
        brand_tone="Warm & Friendly",
    ),
    "PulseLab Studio (Boutique Pilates)": BusinessProfile(
        business_name="PulseLab Reformer Studio",
        category="Boutique Fitness & Wellness Studio",
        description=(
            "Intimate 8-reformer Pilates classes, posture & mobility workshops, and beginner-friendly "
            "core strength sessions led by certified instructors."
        ),
        target_audience="Busy professionals, new parents, and fitness beginners aged 25-45",
        location="Austin, Texas",
        preferred_language="English",
        brand_tone="Playful & Energetic",
    ),
    "Northline Studio (Freelance Designer)": BusinessProfile(
        business_name="Northline Brand Studio",
        category="Freelance Brand & Web Design",
        description=(
            "End-to-end visual identity, packaging refresh, and conversion-focused landing pages "
            "tailored for independent local retailers, cafés, and consultants."
        ),
        target_audience="Local small business founders and solo service providers launching or rebranding",
        location="Toronto, Canada",
        preferred_language="English",
        brand_tone="Professional & Trustworthy",
    ),
}

DEMO_MARKETING_PRESETS: dict[str, dict[str, str]] = {
    "Weekend Pastry Box Bundle": {
        "product_or_service": "Weekend Brunch Pastry Box (6 assorted croissants, cardamom buns & seasonal danishes)",
        "price": "$24",
        "promotional_offer": "Free medium drip coffee or cold brew with every box pre-ordered before Friday 5 PM",
        "campaign_objective": "Drive Direct Orders / Bookings",
    },
    "Intro 3-Class Reformer Pass": {
        "product_or_service": "New Member 3-Class Reformer Pilates Intro Pack",
        "price": "$49",
        "promotional_offer": "Save 40% off drop-in rates + complimentary grip socks for first-time locals this month",
        "campaign_objective": "Increase Local Foot Traffic",
    },
    "2-Week Brand Refresh Sprint": {
        "product_or_service": "Local Business Brand & Website Refresh Sprint",
        "price": "$1,450",
        "promotional_offer": "Includes a free Google Business Profile banner kit for bookings confirmed this week",
        "campaign_objective": "Launch New Product or Service",
    },
}

DEMO_CUSTOMER_MESSAGES: dict[str, dict[str, str]] = {
    "Enquiry — Private Event Catering": {
        "inquiry_type": "Enquiry",
        "customer_message": (
            "Hi! I'm organizing a team appreciation breakfast for 18 people next Thursday morning. "
            "Do you offer pastry platters or coffee boxes, and how far in advance should we book?"
        ),
        "known_policies_or_context": (
            "Open Tue-Sun 7:00 AM - 3:00 PM. Custom catering trays are available with at least 48 hours notice."
        ),
    },
    "Complaint — Missing Item in Pickup": {
        "inquiry_type": "Complaint",
        "customer_message": (
            "I picked up my weekend box an hour ago and just got home to find the almond croissant "
            "was missing and there was a plain one instead. Pretty disappointed since it was for a birthday."
        ),
        "known_policies_or_context": "",
    },
    "Product Question — Allergen & Vegan Options": {
        "inquiry_type": "Product Question",
        "customer_message": (
            "Hello! My sister has a dairy allergy and avoids tree nuts. Do you have any dairy-free "
            "or vegan pastries available on Saturday mornings?"
        ),
        "known_policies_or_context": (
            "We bake a vegan olive-oil rosemary focaccia daily, though our kitchen handles wheat, dairy, and nuts."
        ),
    },
    "Order Question — Status & Refund Request": {
        "inquiry_type": "Order Question",
        "customer_message": (
            "Hi, I placed an online pre-order yesterday (#BH-4821) for Sunday pickup, but I haven't "
            "seen a confirmation email yet. Also, if our plans change, can I get a full refund on Saturday?"
        ),
        "known_policies_or_context": "",
    },
}

DEMO_PLANNER_PRESETS: dict[str, dict[str, str]] = {
    "Balanced Weekly Growth": {
        "weekly_focus": "Highlight signature bestsellers, introduce the team behind the craft, and drive weekend bookings",
        "plan_goal": "Balanced Growth (Awareness + Sales)",
    },
    "Spring Weekend Promo Push": {
        "weekly_focus": "Build excitement for our limited-time weekend bundle offer with social proof and urgency",
        "plan_goal": "Weekend Offer & Foot Traffic Push",
    },
    "New Service Launch Week": {
        "weekly_focus": "Educate local customers on our new offering, answer top FAQs, and invite early-bird signups",
        "plan_goal": "New Product / Service Launch Week",
    },
}
