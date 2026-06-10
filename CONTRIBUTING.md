# Contributing

Thanks for your interest in improving **Oracle to Azure PostgreSQL — The Hard
Way**. This is a learning-oriented lab, so contributions that make the steps
clearer, more correct, or more portable are very welcome.

## Ways to help

- Fix typos, broken links, or unclear instructions in the `docs/` labs.
- Improve portability across operating systems and CPU architectures.
- Add optional appendices (e.g. `ora2pg`, Azure DMS, CSV `COPY` walkthroughs).
- Report issues you hit while working through the labs.

## Guidelines

- Keep the **"hard way" philosophy**: prefer explicit, understandable steps over
  hidden automation. If you add a script, also explain what it does.
- Keep the sample schema and app small and self-contained.
- Never commit secrets. `.env` files are git-ignored — keep it that way.
- Test any command you add on at least one OS before submitting.

## Workflow

1. Fork the repo and create a branch.
2. Make your change.
3. Open a pull request describing what you changed and why.
