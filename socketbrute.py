import socket as sock

HOST = 'CHANGEME'  # reachable IP of the host server
PORT = CHANGEME

def send_login(login, host=HOST, port=PORT, timeout=5):
    """Connect, send the login text, receive a response (with timeout)."""
    with sock.socket(sock.AF_INET, sock.SOCK_STREAM) as s:
        s.settimeout(timeout)
        s.connect((host, port))
        # Adjust message format depending on the server's expected protocol:
        message = login + "\n"   # add newline if server expects lines
        s.sendall(message.encode('utf-8'))

        # Read until the server closes the connection or we hit timeout
        data = bytearray()
        try:
            while True:
                chunk = s.recv(4096)
                if not chunk:
                    break
                data.extend(chunk)
        except sock.timeout:
            # timeout reached; proceed with whatever we've got
            pass

        return data.decode('utf-8', errors='replace')

def main():
    # read login list (skip empty lines)
    with open('newlist.txt', encoding='utf-8') as f:
        logins = [line.strip() for line in f if line.strip()]

    for login in logins:
        try:
            response = send_login(login)
            print(f"Login: {login!r} -> Response: {response}")
        except Exception as e:
            print(f"Login: {login!r} -> ERROR: {e}")

if __name__ == '__main__':
    main()
