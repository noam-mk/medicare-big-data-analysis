from google.oauth2 import service_account

SERVICE_ACCOUNT_FILE = "/Users/noammamodekhan/Documents/gcp/medicareproject-486814-af69030e2e98.json"

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE
)
