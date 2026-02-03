# Markdown Column Alignment Feature - Implementation Complete

This directory contains the implementation of the Markdown table alignment feature for PrettyTable.

## Overview

The Markdown table alignment feature has been successfully implemented in the PrettyTable library. When using `set_style(MARKDOWN)`, the generated table now includes alignment indicators in the header separator row to ensure proper column alignment in rendered Markdown output.

## Implementation Summary

### Changes Made to `src/prettytable/prettytable.py`

1. **Added markdown attribute** in `_set_markdown_style()` method
   - Sets `self.markdown = True` to enable Markdown-specific formatting

2. **Modified `_stringify_hrule()` method**
   - Added check for markdown style flag
   - Routes to `_stringify_hrule_markdown()` when markdown formatting is active

3. **Created `_stringify_hrule_markdown()` method**
   - Generates separator rows with proper alignment indicators:
     - `:---` for left-aligned columns
     - `:---:` for center-aligned columns
     - `---:` for right-aligned columns
   - Preserves column widths and padding while adding alignment colons

### How Alignment Indicators Work

Standard Markdown syntax uses colons in the separator row to indicate column alignment:
- **Left alignment**: `:---` or `:----` (leading colon)
- **Center alignment**: `:---:` or `:-----:` (colons on both sides)
- **Right alignment**: `---:` or `----:` (trailing colon)

When rendered in Markdown viewers (GitHub, GitLab, etc.), these indicators ensure columns display with the correct alignment.

### Example Usage

```python
from prettytable import MARKDOWN, PrettyTable

t = PrettyTable()
t.set_style(MARKDOWN)
t.field_names = ["Left", "Center", "Right"]
t.align["Left"] = "l"
t.align["Center"] = "c"
t.align["Right"] = "r"
t.add_row(["data1", "data2", "data3"])
print(t)
```

Output:
```
| Left  | Center | Right |
|:------|:------:|------:|
| data1 | data2  | data3 |
```

## Testing

### How to Run Tests

```bash
pip install -e .
pip install pytest
pytest tests/test_markdown_align.py -v
```

### Test Results

All 4 tests pass successfully:
- ✓ `test_markdown_default_center_align` - Verifies default center alignment with colons
- ✓ `test_style_align[MARKDOWN]` - Tests mixed left, center, and right alignments
- ✓ `test_markdown_left_align` - Validates left alignment indicators
- ✓ `test_markdown_right_align` - Validates right alignment indicators

## Technical Details

### Default Alignment Behavior

When no explicit alignment is set for a column, PrettyTable defaults to center alignment. The Markdown implementation respects this by adding colons on both sides (`:---:`) for the default case.

### Backward Compatibility

The implementation maintains full backward compatibility with existing code. The markdown flag is only set when `set_style(MARKDOWN)` is explicitly called, ensuring other table styles are unaffected.

### Edge Cases Handled

- Empty tables (no data or field names)
- Mixed column alignments within a single table
- Proper padding and spacing preservation
- Compatibility with other border and junction character settings
