# Assigned values for TDS 2026 May GA2

EMAIL = "23f2005456@ds.study.iitm.ac.in"

# Q1
Q1_ALLOWED_ORIGIN = "https://dash-yren5y.example.com"

# Q2
ISSUER = "https://idp.exam.local"
AUDIENCE = "tds-6pc7f205.apps.exam.local"
PUBLIC_KEY_PEM = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA2okOHspNjgA+2rTLbeuY
cxiP/hG8C6Sb9iwg3yiLAA4HCnpITcbWCSelbvbYGuc3EbNy4xFyf5Cbj5DHJMID
EkryOgyd2giIIIBOUBj8S63uGcnRpOBh9NFatfNwheKuzsPuVNldu6A9cNteNpXc
WyJjG2axVfmq7i6SuKr1JoWYG7xTTAvKPujSl4OtsQfO3h5NepzdfXpr28oNnzfW
ed+zclR6BcmNNo/WVfJ4xyCLSf0BCOgdTgW6PdaChd1l9VDetJZVEgC5tkyvXsfI
SI6iyrYbKR0NEBSqq4XkadEjsCs4F1RncsS4LlgniT7GlkL9Mce3b0wGLs9/7ZIX
dQIDAQAB
-----END PUBLIC KEY-----"""

# Q3, after precedence:
# defaults -> YAML -> .env -> OS environment
Q3_PORT = 8000
Q3_WORKERS = 11
Q3_DEBUG = False
Q3_LOG_LEVEL = "warning"

# Q5
Q5_API_KEY = "ak_k2e9w961hkx0s1g7ht58xigk"

# Q9
Q9_TOTAL_ORDERS = 41
Q9_RATE_LIMIT = 19

# Q10
Q10_ALLOWED_ORIGIN = "https://app-yv4wb0.example.com"
Q10_RATE_LIMIT = 9

# Origin of the examination page. Q10 explicitly requires allowing it.
EXAM_PORTAL_ORIGINS = {
    "https://exam.sanand.workers.dev",
}
