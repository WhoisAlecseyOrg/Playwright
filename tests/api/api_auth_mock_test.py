from unittest.mock import Mock


def test_mock_successful_login():
    response = Mock(status=200)
    response.json.return_value = {"accessToken": "fake-token"}
    request = Mock()
    request.post.return_value = response

    result = request.post(
        "/v1/auth/login",
        data={"email": "user@example.test", "password": "mock-password"},
    )

    request.post.assert_called_once()
    assert result.status == 200
    assert result.json()["accessToken"] == "fake-token"


def test_mock_failed_login():
    response = Mock(status=401)
    response.json.return_value = {"error": "Invalid credentials"}
    request = Mock()
    request.post.return_value = response

    result = request.post(
        "/v1/auth/login",
        data={"email": "user@example.test", "password": "invalid-mock-password"},
    )

    request.post.assert_called_once()
    assert result.status == 401
    assert result.json()["error"] == "Invalid credentials"
