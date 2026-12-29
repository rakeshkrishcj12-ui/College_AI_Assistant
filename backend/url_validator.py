import socket
import ipaddress
from urllib.parse import urlsplit, urlunsplit


def validate_college_url(url):

    # Step 1: Check empty input
    if not url or not url.strip():
        return False, "Please enter a website URL.", None

    url = url.strip()

    # Step 2: Add HTTPS if missing
    if "://" not in url:
        url = "https://" + url

    # Step 3: Check URL structure
    try:
        parsed = urlsplit(url)

        if parsed.scheme not in ("http", "https"):
            return False, "Only HTTP and HTTPS URLs are allowed.", None

        if not parsed.hostname:
            return False, "Invalid website address.", None

        if parsed.username or parsed.password:
            return False, "Login credentials are not allowed.", None

        hostname = parsed.hostname.rstrip(".").lower()
        port = parsed.port

    except ValueError:
        return False, "Invalid URL format or port.", None

    # Step 4: Block local addresses
    if hostname == "localhost" or hostname.endswith(".localhost"):
        return False, "Localhost URLs are not allowed.", None

    if hostname.endswith(".local"):
        return False, "Local network URLs are not allowed.", None

    # Step 5: Allow standard ports only
    if port is not None and port not in (80, 443):
        return False, "Only ports 80 and 443 are allowed.", None

    # Step 6: Check public IP address
    try:
        addresses = socket.getaddrinfo(
            hostname,
            port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM
        )

        if not addresses:
            return False, "Website IP could not be verified.", None

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                return False, "Private or restricted IP address.", None

    except (socket.gaierror, OSError, ValueError):
        return False, "Unable to verify website IP address.", None

    # Step 7: Return clean URL
    clean_url = urlunsplit((
        parsed.scheme,
        parsed.netloc,
        parsed.path or "/",
        parsed.query,
        ""
    ))

    return True, "Website URL validated successfully!", clean_url
