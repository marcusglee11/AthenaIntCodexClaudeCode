import os
import sys

print(f"Python: {sys.version}")

print("\n--- GOOGLE AUTH CHECK ---")
try:
    import google.auth
    credentials, project = google.auth.default()
    print(f"Credentials: {credentials}")
    print(f"Project: {project}")
    if hasattr(credentials, 'refresh_handler'):
         print("Credentials has refresh_handler")
    if hasattr(credentials, 'token'):
         print(f"Token present: {bool(credentials.token)}")
except Exception as e:
    print(f"Google Auth Error: {e}")

print("\n--- ANTIGRAVITY PACKAGE CHECK ---")
try:
    import antigravity
    print(f"antigravity package found: {antigravity.__file__}")
    print(f"dir(antigravity): {dir(antigravity)}")
except ImportError:
    print("antigravity package not found")
except Exception as e:
    print(f"Antigravity Import Error: {e}")

print("\n--- ENV VARS (FILTERED) ---")
for k, v in os.environ.items():
    if any(x in k.upper() for x in ['ANTIGRAVITY', 'GOOGLE', 'TOKEN', 'KEY', 'AUTH', 'GEMINI']):
        # masking potential secrets just in case, showing first/last 4 chars if long
        val_str = v
        if len(v) > 10 and ('KEY' in k.upper() or 'TOKEN' in k.upper()):
             val_str = f"{v[:4]}...{v[-4:]}"
        print(f"{k}={val_str}")
