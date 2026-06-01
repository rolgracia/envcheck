# envcheck

A tiny, zero-dependency CLI that validates your `.env` file against a `.env.example` template. It catches **missing keys**, **empty values**, and (optionally) **undocumented extras** before they break a deploy. Exits non-zero on problems, so it drops straight into CI.

## Why

`.env.example` files drift out of sync with real environments. A forgotten key surfaces as a cryptic runtime crash in production. `envcheck` turns that into a fast, explicit pre-deploy check.

## Usage

```bash
# Defaults: validate ./.env against ./.env.example
python envcheck.py

# Custom files
python envcheck.py --env .env.production --example .env.example

# Strict: also fail if .env has keys not in the template
python envcheck.py --strict
```

## Example output

```
Missing keys (in example, absent from env):
  - DATABASE_URL
Empty keys (present but no value):
  - SECRET_KEY
```

Exit codes: `0` = OK, `1` = problems found, `2` = file error.

## CI example

```yaml
- name: Validate env
  run: python envcheck.py --env .env.ci --example .env.example --strict
```

## Testing

```bash
python -m pytest
```

## License

MIT — see [LICENSE](LICENSE).
