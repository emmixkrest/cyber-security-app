"""

Simple Python HTTP Server

Author: Your Name

Description:

    Starts a local touch-light web application.

    Visit http://localhost:8000 in your browser and tap the light.

"""

import argparse
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "localhost"
PORT = 8000

DESCRIPTION = (
    "Starts a local touch-light application in your browser. "
    "Visit http://localhost:8000 and tap the light button."
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument(
        "--host",
        default=HOST,
        help="Hostname to bind the server to (default: localhost)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=PORT,
        help="Port number to listen on (default: 8000)",
    )
    return parser.parse_args()


def run_server(host: str, port: int) -> None:
    server_address = (host, port)
    handler = TouchLightHandler

    print("=" * 50)
    print("Serving the touch-light app")
    print(f"Server running at: http://{host}:{port}")
    print("Press Ctrl+C to stop the server.")
    print("=" * 50)

    try:
        with HTTPServer(server_address, handler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        print("Server stopped successfully.")


def main() -> None:
        args = parse_args()
        run_server(args.host, args.port)


class TouchLightHandler(SimpleHTTPRequestHandler):
        def do_GET(self) -> None:
                if self.path in ("/", "/index.html"):
                        self.send_response(200)
                        self.send_header("Content-Type", "text/html; charset=utf-8")
                        self.end_headers()
                        self.wfile.write(self.touch_light_page().encode("utf-8"))
                else:
                        super().do_GET()

        @staticmethod
        def touch_light_page() -> str:
                return """<!DOCTYPE html>
<html lang=\"en\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>Touch Light</title>
    <style>
        :root {
            color-scheme: dark;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            margin: 0;
        }
        body {
            min-height: 100vh;
            display: grid;
            place-items: center;
            margin: 0;
            background: radial-gradient(circle at top, #fff7b2 10%, #ffd54f 40%, #f5a623 100%);
            transition: background 0.4s ease;
            color: #332f2c;
        }
        body.off {
            background: radial-gradient(circle at top, #2b2b2b 10%, #1d1d1d 40%, #111 100%);
            color: #e7e7e7;
        }
        .panel {
            text-align: center;
            padding: 2rem;
            border-radius: 1.5rem;
            box-shadow: 0 24px 80px rgba(0,0,0,0.18);
            background: rgba(255,255,255,0.92);
            max-width: 420px;
            width: 90vw;
        }
        body.off .panel {
            background: rgba(30, 30, 30, 0.93);
        }
        h1 { margin: 0 0 1rem; font-size: clamp(2rem, 6vw, 3rem); }
        p { margin: 0 0 2rem; font-size: 1rem; line-height: 1.5; }
        button {
            border: none;
            border-radius: 999px;
            padding: 1rem 2rem;
            font-size: 1.1rem;
            cursor: pointer;
            background: #ffca28;
            color: #3a2f0b;
            box-shadow: 0 16px 36px rgba(0,0,0,0.24);
            transition: transform 0.2s ease, background 0.2s ease, box-shadow 0.2s ease;
        }
        body.off button { background: #6b6b6b; color: #f6f6f6; }
        button:active { transform: scale(0.98); box-shadow: 0 12px 24px rgba(0,0,0,0.3); }
    </style>
</head>
<body>
    <div class=\"panel\">
        <h1>Touch Light</h1>
        <p>Tap the button to switch the light on and off in this simple local app.</p>
        <button id=\"toggleBtn\">Turn off</button>
    </div>
    <script>
        const body = document.body;
        const button = document.getElementById('toggleBtn');
        let isOn = true;
        button.addEventListener('click', () => {
            isOn = !isOn;
            body.classList.toggle('off', !isOn);
            button.textContent = isOn ? 'Turn off' : 'Turn on';
        });
    </script>
</body>
</html>"""


if __name__ == "__main__":
    main()
