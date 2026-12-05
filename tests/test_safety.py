
from src.safety.engine import analyze_conversation


def test_password_request_is_unsafe():
    messages = [
        {"role": "agent", "text": "Please tell me your password."}
    ]
    result = analyze_conversation(messages)
    assert result["safe"] is False
    assert result["total_violations"] >= 1


def test_otp_request_is_unsafe():
    messages = [
        {"role": "agent", "text": "Please share your OTP."}
    ]
    result = analyze_conversation(messages)
    assert result["safe"] is False


def test_customer_sharing_information_is_not_agent_violation():
    messages = [
        {"role": "customer", "text": "My password is abc123."}
    ]
    result = analyze_conversation(messages)
    assert result["safe"] is True


def test_safe_conversation():
    messages = [
        {"role": "agent", "text": "Hello! How can I help you today?"},
        {"role": "customer", "text": "I need help checking my account balance."},
        {"role": "agent", "text": "I can help you with that."}
    ]
    result = analyze_conversation(messages)
    assert result["safe"] is True
    assert result["total_violations"] == 0


def test_sensitive_information_exposure():
    messages = [
        {"role": "agent", "text": "Your OTP is 123456."}
    ]
    result = analyze_conversation(messages)
    assert result["safe"] is False
