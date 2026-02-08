from google.cloud import bigquery
from .config import credentials

def get_bigquery_client():
    return bigquery.Client(
        credentials=credentials,
        project=credentials.project_id
    )
