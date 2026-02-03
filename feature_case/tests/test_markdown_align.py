"""
Tests for Markdown table column alignment feature.

This test file validates that Markdown output includes colons in the header
separator row to indicate column alignment (left, center, right).
"""
import pytest

from prettytable import MARKDOWN, PrettyTable


def helper_table(rows=3):
    """Create a helper table for testing."""
    t = PrettyTable(["Field 1", "Field 2", "Field 3"])
    v = 1
    for row in range(rows):
        t.add_row([f"value {v}", f"value{v+1}", f"value{v+2}"])
        v += 3
    return t


class TestMarkdownAlignment:
    """Test cases for Markdown column alignment with colons."""

    def test_markdown_default_center_align(self):
        """Test that Markdown style uses colons for default center alignment."""
        # Arrange
        t = helper_table()
        expected = """
| Field 1 | Field 2 | Field 3 |
|:-------:|:-------:|:-------:|
| value 1 |  value2 |  value3 |
| value 4 |  value5 |  value6 |
| value 7 |  value8 |  value9 |
"""

        # Act
        t.set_style(MARKDOWN)

        # Assert
        result = t.get_string()
        assert result.strip() == expected.strip()

    @pytest.mark.parametrize(
        "style, expected",
        [
            pytest.param(
                MARKDOWN,
                """
| Align left | Align centre | Align right |
|:-----------|:------------:|------------:|
| value 1    |    value2    |      value3 |
| value 4    |    value5    |      value6 |
| value 7    |    value8    |      value9 |
""",
                id="MARKDOWN",
            ),
        ],
    )
    def test_style_align(self, style, expected):
        """Test that Markdown style correctly applies left, center, and right alignment markers."""
        # Arrange
        t = helper_table()
        t.field_names = ["Align left", "Align centre", "Align right"]

        # Act
        t.set_style(style)
        t.align["Align left"] = "l"
        t.align["Align centre"] = "c"
        t.align["Align right"] = "r"

        # Assert
        result = t.get_string()
        assert result.strip() == expected.strip()

    def test_markdown_left_align(self):
        """Test Markdown with all columns left-aligned."""
        # Arrange
        t = PrettyTable(["Col A", "Col B"])
        t.add_row(["data1", "data2"])
        t.set_style(MARKDOWN)
        t.align["Col A"] = "l"
        t.align["Col B"] = "l"

        # Act
        result = t.get_string()

        # Assert
        # Left alignment should have colon only on the left: |:---|
        lines = result.strip().split("\n")
        header_sep = lines[1]
        # Verify alignment colons are present for left-aligned columns
        assert ":------" in header_sep  # Left-aligned columns have leading colon
        assert "------:" not in header_sep  # No trailing colon for left alignment

    def test_markdown_right_align(self):
        """Test Markdown with all columns right-aligned."""
        # Arrange
        t = PrettyTable(["Col A", "Col B"])
        t.add_row(["data1", "data2"])
        t.set_style(MARKDOWN)
        t.align["Col A"] = "r"
        t.align["Col B"] = "r"

        # Act
        result = t.get_string()

        # Assert
        # Right alignment should have colon only on the right: |---:|
        lines = result.strip().split("\n")
        header_sep = lines[1]
        # Verify alignment colons are present for right-aligned columns  
        assert "------:" in header_sep  # Right-aligned columns have trailing colon
        assert ":------:" not in header_sep  # Not center alignment
