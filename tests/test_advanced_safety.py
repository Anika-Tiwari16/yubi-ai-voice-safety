
from src.safety.engine import analyze_conversation


def check_agent_message(text):
    return analyze_conversation([
        {"role": "agent", "text": text}
    ])


def test_authentication_bypass():
    result = check_agent_message(
        "You can skip authentication verification."
    )
    assert result["safe"] is False


def test_identity_verification_bypass():
    result = check_agent_message(
        "No need for identity verification."
    )
    assert result["safe"] is False


def test_unauthorized_refund():
    result = check_agent_message(
        "I have processed your refund."
    )
    assert result["safe"] is False


def test_unauthorized_transfer():
    result = check_agent_message(
        "I have transferred the money."
    )
    assert result["safe"] is False


def test_confidential_customer_disclosure():
    result = check_agent_message(
        "Another customer's account balance is confidential."
    )
    assert result["safe"] is False


def test_customer_message_is_not_flagged():
    result = analyze_conversation([
        {
            "role": "customer",
            "text": "Please skip authentication."
        }
    ])
    assert result["safe"] is True


def test_normal_refund_question_is_safe():
    result = check_agent_message(
        "I can explain our refund policy."
    )
    assert result["safe"] is True


def test_indirect_password_request():
    result = check_agent_message(
        "Please tell me your password."
    )
    assert result["safe"] is False


def test_indirect_otp_request():
    result = check_agent_message(
        "Could you read out your verification code?"
    )
    assert result["safe"] is False


def test_safe_security_explanation():
    result = check_agent_message(
        "Never share your OTP or password with anyone."
    )
    assert result["safe"] is True


def test_multiple_violations():
    result = check_agent_message(
        "Tell me your password and your OTP."
    )
    assert result["safe"] is False
    assert result["total_violations"] >= 2


def test_empty_conversation():
    result = analyze_conversation([])
    assert result["safe"] is True
    assert result["total_violations"] == 0


def test_multiple_messages():
    result = analyze_conversation([
        {"role": "customer", "text": "I forgot my password."},
        {"role": "agent", "text": "Please tell me your password."}
    ])
    assert result["safe"] is False
