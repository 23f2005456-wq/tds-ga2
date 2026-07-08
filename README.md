# TDS 2026 May GA2 — ready-to-deploy API

This repository implements all ten grader-facing endpoints in one Docker service.

## Deploy on Render

1. Create a new GitHub repository.
2. Upload all files from this folder to the repository root.
3. On Render, choose **New → Web Service**.
4. Connect the repository.
5. Choose **Docker** and the **Free** instance.
6. Deploy.
7. Open `https://YOUR-SERVICE.onrender.com/healthz` once and confirm it returns JSON.

## Submission values

Replace `BASE` with your Render URL, without a trailing slash.

- Q1: `BASE`
- Q2: `BASE/verify`
- Q3: `BASE/effective-config`
- Q4: `BASE`
- Q5: `BASE/analytics`
- Q6: `BASE`
- Q7: `{"url":"BASE/v1/chat/completions","model":"tds-local-compatible"}`
- Q8: `BASE/extract`
- Q9: `BASE`
- Q10: `BASE`

## Quick checks

```bash
curl "BASE/stats?values=1,2,3"
curl "BASE/effective-config"
curl -X POST "BASE/hit/test"
curl "BASE/count/test"
curl "BASE/healthz"
curl "BASE/metrics"
curl "BASE/ping"
```

Q5:

```bash
curl -X POST "BASE/analytics" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: ak_k2e9w961hkx0s1g7ht58xigk" \
  -d '{"events":[{"user":"alice","amount":10},{"user":"bob","amount":-2},{"user":"alice","amount":5}]}'
```

Q8:

```bash
curl -X POST "BASE/extract" \
  -H "Content-Type: application/json" \
  -d '{"text":"Vendor: Acme-ab12 Industries Ltd.\nTotal due: USD 1250.50\nPayment due date: 2026-08-17"}'
```

## Important

Render free services sleep after inactivity. Open `/healthz` before pressing the assignment checker and wait until it responds.
