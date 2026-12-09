# 01: Set up the lab

## Learning objective

Prepare a local Python environment, configure the API, and use the doctor to check it.

## Why this matters

API work depends on a compatible Python version, installed packages, a valid key, and a model your account can use. Checking those first makes later errors easier to diagnose.

## Steps

1. From the repository root, install the project:

   ```bash
   make setup
   ```

2. Create your private environment file:

   ```bash
   cp .env.example .env
   ```

3. Open `.env` and set `OPENAI_API_KEY` to your API key and `OPENAI_MODEL` to a model available to your account. Do not commit or share `.env`.
4. Run the setup doctor:

   ```bash
   make doctor
   ```

   It checks Python, dependencies, both settings, and makes one small API request. Read `scripts/doctor.py` and complete `starter/scripts/doctor.py` to see how it works.

## Check your work

```bash
make check-01
```

The default target is `starter`. After completing the doctor TODO, check the reference implementation with `make check-01 TARGET=app`.

## Troubleshooting

- **The doctor says a key or model is missing.** Check that `.env` exists in the repository root, contains both variable names, and was saved.
- **The API check returns an authentication or model error.** Replace an invalid key, or choose a model your account can access, then run `make doctor` again.
