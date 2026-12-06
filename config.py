from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("ORS_API_KEY")
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
# Support ("Treat me a coffee") details shown in the sidebar when a
# visitor taps the support button. Fill in the bank / wallet name and
# the account number or IBAN that should be displayed.
SUPPORT_NAME = "Muhammad Ubaid"
SUPPORT_BANK = "NayaPay / JazzCash"
SUPPORT_ACCOUNT = "03323163610"
