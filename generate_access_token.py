from fyers_apiv3 import fyersModel
import os 
from dotenv import load_dotenv
load_dotenv()
# ── Fill these in ──────────────────────────────────────
client_id    = os.getenv("client_id")      
secret_key   = os.getenv("secret_key")     

# Paste the auth_code you copied from the browser URL
auth_code = os.getenv("auth_code")

# ───────────────────────────────────────────────────────

appSession = fyersModel.SessionModel(
    client_id  = client_id,
    secret_key = secret_key,
    grant_type = "authorization_code"
)

appSession.set_token(auth_code)
response = appSession.generate_token()

print("=== Full Response ===")
print(response)

try:
    access_token = response["access_token"]
    print("\n=== SUCCESS ===")
    print("Your access token:")
    print(access_token)
    print("\nCopy this token and paste it into step3_use_api.py")
except Exception as e:
    print(f"\n=== FAILED ===")
    print(f"Error: {e}")
    print(f"Response was: {response}")
