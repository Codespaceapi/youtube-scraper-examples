# Contributing

Thanks for helping! Good first contributions:

- A new example for a real situation (add a row to `docs/use-cases.md`)
- An example in another language (Go, Ruby, PHP, C#)
- A fix for a typo or a broken link
- A better error message in `python/common.py`

## Rules

1. Keep examples short and runnable. One file, one situation, a docstring that says how to run it and what it costs.
2. Every example that runs an Actor must set a spending limit.
3. Never commit tokens, `.env` files, or output data. Never put real people's comments or personal data in sample files.
4. No code that bypasses YouTube's access controls, logs into accounts, or downloads video files.
5. Run `python -m unittest discover -s tests` before you open a pull request.

Be kind. Maintainers are volunteers.
