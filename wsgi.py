import os
import threading
import webbrowser

from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    if not os.getenv("NO_BROWSER"):
        threading.Timer(1.5, webbrowser.open, [f"http://127.0.0.1:{port}"]).start()
    app.run(host="127.0.0.1", port=port)
