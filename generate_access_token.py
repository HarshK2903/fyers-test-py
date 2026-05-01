from fyers_apiv3 import fyersModel
import os 
from dotenv import load_dotenv
load_dotenv()
# ── Fill these in ──────────────────────────────────────
client_id    = os.getenv("client_id")       # same as step 1
secret_key   = os.getenv("secret_key")     # same as step 1

# Paste the auth_code you copied from the browser URL
# auth_code  = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhcHBfaWQiOiJPUU1YRFZCSlVBIiwidXVpZCI6ImY5ODYwMzkzNzYxYTQxNjViZGIzZjExOTVmMTcxMWI1IiwiaXBBZGRyIjoiIiwibm9uY2UiOiIiLCJzY29wZSI6IiIsImRpc3BsYXlfbmFtZSI6IkZBSjA1NzcwIiwib21zIjoiSzEiLCJoc21fa2V5IjoiOTRkMjEzODA5MTc3MDEwOWEwZDliOTJjZjRjMjg5YjI2ZjAwMDM5Yjg0MDBkZTAyYTY4OTNlNDYiLCJpc0RkcGlFbmFibGVkIjoiTiIsImlzTXRmRW5hYmxlZCI6Ik4iLCJhdWQiOiJbXCJkOjFcIixcIng6MFwiXSIsImV4cCI6MTc3NzY1OTA5MSwiaWF0IjoxNzc3NjI5MDkxLCJpc3MiOiJhcGkubG9naW4uZnllcnMuaW4iLCJuYmYiOjE3Nzc2MjkwOTEsInN1YiI6ImF1dGhfY29kZSJ9.r-GLMNRvzbB-MHvZkLiUnrLUX937yO2DVdOB-DRtHBI"   # e.g. "eyJ0eXAiOiJKV1..."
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
