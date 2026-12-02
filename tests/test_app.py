"""Automated unit and Streamlit AppTest suite for LocalLift AI."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from google.genai import errors
from streamlit.testing.v1 import AppTest

import config
from data.sample_data import DEMO_BUSINESSES
from models import (
    BusinessProfile,
    ContentDay,
    ContentPlan,
    CustomerReplyRequest,
    CustomerReplyResult,
    MarketingPack,
    MarketingRequest,
)
from services.gemini_service import (
    ApiRequestError,
    InvalidInputError,
    MissingApiKeyError,
    RateLimitError,
    generate_content_plan,
    generate_customer_reply,
    generate_marketing_pack,
)


def _sample_profile() -> BusinessProfile:
    return next(iter(DEMO_BUSINESSES.values()))


def _sample_marketing_pack() -> MarketingPack:
    return MarketingPack(
        instagram_caption="Fresh out of the oven in Portland! Grab our Weekend Brunch Pastry Box.",
        whatsapp_message="Hi neighbor! Pre-order our $24 Weekend Pastry Box before Fri 5 PM for a free coffee.",
        google_business_post="Weekend Brunch Pastry Boxes are back at Bloom & Hearth Bakery in Portland.",
        hashtags=["#PortlandBakery", "#SourdoughLove", "#WeekendBrunch", "#SupportLocalPDX"],
        cta_suggestions=["Pre-order by Friday 5 PM", "Stop by this weekend", "Reply to reserve your box"],
    )


def _sample_customer_reply() -> CustomerReplyResult:
    return CustomerReplyResult(
        reply_message=(
            "Thank you for reaching out! I'm checking on order #BH-4821 now and will confirm "
            "your pickup details shortly. Please also let us know if you'd like us to review our cancellation policy."
        ),
        detected_intent="Customer is asking for order confirmation status and refund eligibility.",
        tone_used="Warm, empathetic, and professional",
        missing_details_to_verify=[
            "Confirm whether order #BH-4821 appears in the POS/order system.",
            "Confirm store cancellation and refund policy for Sunday pre-orders.",
        ],
    )


def _sample_content_plan() -> ContentPlan:
    days = [
        ContentDay(
            day=f"Day {idx} - {'Mon Tue Wed Thu Fri Sat Sun'.split()[idx - 1]}",
            topic=f"Local Spotlight Topic {idx}",
            content_type=["Instagram Reel", "Carousel Post", "Stories Poll", "Google Business Update", "WhatsApp Broadcast", "Customer Spotlight", "Behind-the-Scenes"][idx - 1],
            caption=f"Sample ready-to-post caption for day {idx}.",
            call_to_action=f"Visit us today (Day {idx})!",
        )
        for idx in range(1, 8)
    ]
    return ContentPlan(weekly_theme="Neighborhood Craft & Weekend Brunch", days=days)


def test_config_reads_env_and_default_model(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_MODEL", raising=False)

    assert config.get_gemini_api_key() == ""
    assert config.is_api_configured() is False
    assert config.get_gemini_model() == config.DEFAULT_GEMINI_MODEL

    monkeypatch.setenv("GEMINI_API_KEY", "test-key-123")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-2.5-pro")

    assert config.get_gemini_api_key() == "test-key-123"
    assert config.is_api_configured() is True
    assert config.get_gemini_model() == "gemini-2.5-pro"


def test_missing_api_key_raises_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    profile = _sample_profile()
    req = MarketingRequest(product_or_service="Sourdough Loaf")

    with pytest.raises(MissingApiKeyError):
        generate_marketing_pack(profile, req)


def test_empty_inputs_raise_invalid_input_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    profile = _sample_profile()

    with pytest.raises(InvalidInputError):
        generate_marketing_pack(profile, MarketingRequest(product_or_service="   "))

    with pytest.raises(InvalidInputError):
        generate_customer_reply(profile, CustomerReplyRequest(customer_message="   "))

    with pytest.raises(InvalidInputError):
        generate_content_plan(profile, "   ", "Balanced Growth")

    bad_profile = BusinessProfile(
        business_name="   ",
        category="Bakery",
        description="Fresh bread",
        target_audience="Locals",
        location="Portland",
    )
    with pytest.raises(InvalidInputError):
        generate_marketing_pack(bad_profile, MarketingRequest(product_or_service="Croissant"))


def test_generate_marketing_pack_calls_sdk_with_structured_schema(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-2.5-flash")

    expected = _sample_marketing_pack()
    mock_client = MagicMock()
    mock_client.models.generate_content.return_value = SimpleNamespace(parsed=expected, text=None)

    with patch("services.gemini_service.genai.Client", return_value=mock_client) as client_cls:
        result = generate_marketing_pack(
            _sample_profile(),
            MarketingRequest(
                product_or_service="Weekend Brunch Pastry Box",
                price="$24",
                promotional_offer="Free coffee",
                campaign_objective="Drive Direct Orders / Bookings",
            ),
        )

    assert result == expected
    client_cls.assert_called_once_with(api_key="test-key")
    call_kwargs = mock_client.models.generate_content.call_args.kwargs
    assert call_kwargs["model"] == "gemini-2.5-flash"
    assert call_kwargs["config"].response_mime_type == "application/json"
    assert call_kwargs["config"].response_schema is MarketingPack
    assert "Bloom & Hearth Bakery" in call_kwargs["contents"]


def test_generate_customer_reply_enforces_grounding_prompt(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    expected = _sample_customer_reply()
    mock_client = MagicMock()
    mock_client.models.generate_content.return_value = SimpleNamespace(parsed=expected, text=None)

    with patch("services.gemini_service.genai.Client", return_value=mock_client):
        result = generate_customer_reply(
            _sample_profile(),
            CustomerReplyRequest(
                customer_message="Where is my order #BH-4821 and can I get a refund?",
                inquiry_type="Order Question",
                known_policies_or_context="",
            ),
        )

    assert result == expected
    call_kwargs = mock_client.models.generate_content.call_args.kwargs
    sys_inst = call_kwargs["config"].system_instruction
    assert "NEVER invent" in sys_inst
    assert "Order Question" in call_kwargs["contents"]


def test_rate_limit_and_api_errors_are_mapped_gracefully(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    mock_client = MagicMock()
    mock_client.models.generate_content.side_effect = errors.APIError(
        429, {"error": {"message": "RESOURCE_EXHAUSTED"}}
    )

    with patch("services.gemini_service.genai.Client", return_value=mock_client):
        with pytest.raises(RateLimitError):
            generate_marketing_pack(_sample_profile(), MarketingRequest(product_or_service="Coffee"))

    mock_client.models.generate_content.side_effect = errors.APIError(
        401, {"error": {"message": "Invalid API key"}}
    )
    with patch("services.gemini_service.genai.Client", return_value=mock_client):
        with pytest.raises(ApiRequestError) as auth_exc:
            generate_marketing_pack(_sample_profile(), MarketingRequest(product_or_service="Coffee"))
        assert "Authentication failed" in str(auth_exc.value)


def test_fallback_json_parsing_when_parsed_is_none(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    expected = _sample_content_plan()
    mock_client = MagicMock()
    mock_client.models.generate_content.return_value = SimpleNamespace(
        parsed=None,
        text=expected.model_dump_json(),
    )

    with patch("services.gemini_service.genai.Client", return_value=mock_client):
        result = generate_content_plan(_sample_profile(), "Weekend brunch specials", "Balanced Growth")

    assert len(result.days) == 7
    assert result.weekly_theme == expected.weekly_theme


def test_streamlit_app_all_pages_and_workflows(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    at = AppTest.from_file("../app.py", default_timeout=10)
    at.run()
    assert not at.exception

    # Switch to Business Profile via sidebar radio and save custom business details
    at.sidebar.radio[0].set_value("Business Profile").run()
    assert not at.exception
    at.text_input(key="bp_name").set_value("Cedar & Clay Ceramics")
    at.button[1].click().run()  # Form submit button "Save Business Profile"
    assert not at.exception
    assert at.session_state["business_profile"].business_name == "Cedar & Clay Ceramics"

    # Navigate to Marketing Studio and generate mocked marketing pack
    at.sidebar.radio[0].set_value("Marketing Studio").run()
    assert not at.exception

    with patch("ui.pages.generate_marketing_pack", return_value=_sample_marketing_pack()):
        at.button[1].click().run()  # Form submit button "Generate Marketing Assets"
    assert not at.exception
    assert at.session_state["mkt_edit_instagram"] == _sample_marketing_pack().instagram_caption

    # Verify user can edit generated output in place
    at.text_area(key="mkt_edit_instagram").set_value("Edited custom Instagram caption!").run()
    assert at.session_state["mkt_edit_instagram"] == "Edited custom Instagram caption!"

    # Navigate to Customer Replies and generate mocked customer reply
    at.sidebar.radio[0].set_value("Customer Replies").run()
    assert not at.exception

    with patch("ui.pages.generate_customer_reply", return_value=_sample_customer_reply()):
        at.button[1].click().run()
    assert not at.exception
    assert "order #BH-4821" in at.session_state["reply_edit_message"]

    # Navigate to Content Planner and generate mocked 7-day plan
    at.sidebar.radio[0].set_value("Content Planner").run()
    assert not at.exception

    with patch("ui.pages.generate_content_plan", return_value=_sample_content_plan()):
        at.button[1].click().run()
    assert not at.exception
    assert len(at.session_state["content_plan"].days) == 7
    assert at.session_state["plan_edit_caption_0"] == "Sample ready-to-post caption for day 1."


def test_streamlit_dashboard_nav_demo_loaders_and_missing_key_ui(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    at = AppTest.from_file("../app.py", default_timeout=10)
    at.run()
    assert not at.exception
    assert len(at.warning) >= 1

    # Load second demo business from Dashboard
    at.selectbox(key="dashboard_demo_select").set_value("PulseLab Studio (Boutique Pilates)").run()
    at.button(key="dashboard_load_demo").click().run()
    assert not at.exception
    assert at.session_state["business_profile"].business_name == "PulseLab Reformer Studio"

    # Click Dashboard quick-launch button to Marketing Studio
    at.button(key="nav_dash_mkt").click().run()
    assert not at.exception
    assert at.session_state["current_page"] == "Marketing Studio"

    # Load a Marketing demo preset
    at.selectbox(key="mkt_demo_select").set_value("Intro 3-Class Reformer Pass").run()
    at.button(key="mkt_load_demo").click().run()
    assert not at.exception
    assert "Reformer Pilates" in at.session_state["mkt_product"]

    # Attempt generation without GEMINI_API_KEY -> shows clean error, no fake output
    at.button[1].click().run()
    assert not at.exception
    assert len(at.error) == 1
    assert "GEMINI_API_KEY" in at.error[0].value
    assert at.session_state["marketing_pack"] is None

    # Load a Customer Replies demo preset
    at.sidebar.radio[0].set_value("Customer Replies").run()
    at.selectbox(key="reply_demo_select").set_value("Order Question — Status & Refund Request").run()
    at.button(key="reply_load_demo").click().run()
    assert not at.exception
    assert at.session_state["reply_inquiry_type"] == "Order Question"

    # Load a Content Planner demo preset
    at.sidebar.radio[0].set_value("Content Planner").run()
    at.selectbox(key="plan_demo_select").set_value("Spring Weekend Promo Push").run()
    at.button(key="plan_load_demo").click().run()
    assert not at.exception
    assert "weekend bundle" in at.session_state["plan_weekly_focus"].lower()


def test_about_page_and_recent_activity_tracking(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    at = AppTest.from_file("../app.py", default_timeout=10)
    at.run()
    assert not at.exception
    assert at.session_state["recent_activity"] == []

    # Open About page via Dashboard quick-access button
    at.button(key="nav_dash_about").click().run()
    assert not at.exception
    assert at.session_state["current_page"] == "About"

    # Open About page via sidebar radio and verify clean render
    at.sidebar.radio[0].set_value("Dashboard").run()
    at.sidebar.radio[0].set_value("About").run()
    assert not at.exception

    # Generate marketing content and verify real recent activity is recorded
    at.sidebar.radio[0].set_value("Marketing Studio").run()
    with patch("ui.pages.generate_marketing_pack", return_value=_sample_marketing_pack()):
        at.button[1].click().run()
    assert not at.exception
    assert len(at.session_state["recent_activity"]) == 1
    assert at.session_state["recent_activity"][0]["workflow"] == "AI Marketing Studio"

    # Return to Dashboard and verify activity renders cleanly without exception
    at.sidebar.radio[0].set_value("Dashboard").run()
    assert not at.exception

