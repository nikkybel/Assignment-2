# Pantseller

## Invoice Dispute Feature

Added `dispute_invoice` function and corresponding pytest tests.

### Run tests

```bash
pip install -e .
pytest
```

## Structure

- `src/invoice.py`: Invoice model and dispute logic.
- `tests/test_invoice.py`: Tests for Funded, Delivered (success), Pending (reject).
