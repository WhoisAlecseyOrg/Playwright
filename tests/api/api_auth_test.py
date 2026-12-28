def test_login_with_valid_credentials_returns_tokens_and_user(api_request, api_credentials):
    email, password = api_credentials
    response = api_request.post(
        "/v1/auth/login",
        data={"email": email, "password": password},
    )

    assert response.status == 200
    body = response.json()
    data = body["data"]
    assert data["tokenType"] == "Bearer"
    assert data["accessToken"]
    assert data["refreshToken"]
    assert data["expiresIn"] > 0
    assert data["user"]["email"] == email
    assert data["user"]["id"]


def test_login_with_invalid_password_returns_unauthorized(api_request, api_credentials):
    email, _ = api_credentials
    response = api_request.post(
        "/v1/auth/login",
        data={"email": email, "password": "WrongPassword"},
    )

    assert response.status == 401
    body = response.json()
    assert body["error"]["code"] == "INVALID_CREDENTIALS"
    assert body["error"]["status"] == 401
