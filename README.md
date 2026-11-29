# lazygram

A small convenience layer around aiogram. The current 1.x API uses an inheritance-based
bot class; the composition-based 2.x API is being developed separately.

## Requirements

- Python 3.12
- uv

## Development

```bash
uv sync
uv run python -c "from lazygram import LazyGram; print(LazyGram)"
```

Build distributions with:

```bash
uv build
```

## API direction

The current release remains compatible with the existing 1.x bot projects. The next major
release will introduce a composition-based application API and a migration guide.
