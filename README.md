# EggLogs

Data-driven boiled egg timing. Dad + Seb build.

- `api/cook_time.py` - Vercel Python function that returns the cook time in seconds.
  Try: `/api/cook_time?weight_g=58&start_temp=fridge&doneness=jammy`
- The formula in it is a placeholder until the real model is written.
- Secrets (Google credentials) never go in the repo. They live in Vercel environment variables.
