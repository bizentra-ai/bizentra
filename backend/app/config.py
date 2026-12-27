import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./businessos.db')
SECRET_KEY = os.environ['SECRET_KEY']
if len(SECRET_KEY) < 32:
    raise RuntimeError('SECRET_KEY must contain at least 32 characters')
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://127.0.0.1:5173')
_configured_frontend_urls = os.getenv('FRONTEND_URLS', '')
# Keep the single-value setting backwards compatible while allowing a deployed
# custom domain and its platform URL to be used together. Origins are matched
# exactly by the CORS middleware; paths and trailing slashes are not valid here.
FRONTEND_URLS = list(dict.fromkeys(
    [origin.strip().rstrip('/') for origin in [_configured_frontend_urls, FRONTEND_URL]
    for origin in origin.split(',') if origin.strip()]
    + ['https://bizentra.site', 'https://bizentraai-fe263694.aic.com']
))
EMAIL_HOST = os.getenv('EMAIL_HOST', '')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME', '')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', '')
EMAIL_FROM = os.getenv('EMAIL_FROM', '')
