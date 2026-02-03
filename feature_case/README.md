# Markdown Column Alignment Feature Case - Baseline

This is the baseline (before improvement) version for testing the Markdown column alignment feature.

## Expected Behavior

Tests in this directory should **FAIL** because the baseline implementation does not include the Markdown alignment feature.

## How to Run Tests

```bash
# Install dependencies
pip install -e .
pip install pytest wcwidth

# Run tests (expected to FAIL)
pytest tests/test_markdown_align.py -v
```

## Purpose

This baseline is used to verify that:
1. The tests correctly identify the missing feature
2. The feature improvement is necessary and measurable

## Improvement

✅ **Markdown header separator now includes alignment markers**

- When `set_style(MARKDOWN)` is used, the header separator row now includes `:` markers to indicate column alignment for rendered Markdown (e.g. `|:---|`, `|:---:|`, `|---:|`).
- This makes rendered tables on platforms like GitHub respect left, center, and right alignment.

Run the tests to confirm the behaviour:

```bash
pip install -e .
pip install pytest wcwidth
pytest tests/test_markdown_align.py -v
```
