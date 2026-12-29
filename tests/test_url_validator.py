import socket

from backend.url_validator import validate_college_url


def test_empty_url():
    result = validate_college_url("")
    assert result[0] is False


def test_localhost_blocked():
    result = validate_college_url("http://localhost")
    assert result[0] is False


def test_credentials_blocked():
    result = validate_college_url(
        "https://user:password@example.com"
    )
    assert result[0] is False


def test_valid_public_url(monkeypatch):

    def fake_getaddrinfo(*args, **kwargs):
        return [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                6,
                "",
                ("8.8.8.8", 443)
            )
        ]

    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        fake_getaddrinfo
    )

    result = validate_college_url("https://example.com")

    assert result[0] is True
    assert result[2] == "https://example.com/"


def test_invalid_scheme():
    result = validate_college_url("ftp://example.com")
    assert result[0] is False