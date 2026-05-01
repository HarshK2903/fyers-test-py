from fyers_apiv3 import fyersModel
from dotenv import load_dotenv
import os
import webbrowser
#load .env files
load_dotenv()


# ── Fill these in ──────────────────────────────────────
redirect_uri = os.getenv("redirect_uri")   # must match your app's redirect URI
client_id    = os.getenv("client_id")               # e.g. "XC4EXXXXM-100"
secret_key   = os.getenv("secret_key")           # e.g. "MH4XXXTJ5"
# ───────────────────────────────────────────────────────

grant_type    = "authorization_code"
response_type = "code"
state         = "sample"

appSession = fyersModel.SessionModel(
    client_id     = client_id,
    redirect_uri  = redirect_uri,
    response_type = response_type,
    state         = state,
    secret_key    = secret_key,
    grant_type    = grant_type
)

generateTokenUrl = appSession.generate_authcode()

print("=== LOGIN URL ===")
print(generateTokenUrl)
print("=== Opening in browser... ===")
print("After login, copy the auth_code from the browser URL and paste into step2.py")

webbrowser.open(generateTokenUrl, new=1)
