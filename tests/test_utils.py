from datetime import date
from json import load
from os import path
from unittest import TestCase

from polta_md.utils import (
  extract_cells,
  is_table_line_formatting,
  remove_md_properties,
  string_to_date,
)


class TestUtils(TestCase):
  """Test cases for various utility functions"""
  td_dir: str = path.join('tests', 'testing_data', 'utils')

  def test_extract_cells(self) -> None:
    """Ensure cells can be extracted correctly"""
    fp: str = path.join(self.td_dir, 'input-extract-cells.json')
    assert path.exists(fp)
    with open(fp, 'r') as file:
      for test_case in load(file):
        assert extract_cells(test_case['input']) \
          == test_case['output']

      # Ensure malformed inputs are caught
      self.assertRaises(TypeError, extract_cells, True)
      self.assertRaises(ValueError, extract_cells, 'TEST')
      self.assertRaises(ValueError, extract_cells, '| TEST')

  def test_is_table_line_formatting(self) -> None:
    """Ensure markdown table formatting lines are identified properly"""
    fp: str = path.join(self.td_dir, 'input-is-table-line-formatting.json')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      test_cases: list[dict] = load(file)
      assert test_cases

      for test_case in test_cases:
        assert is_table_line_formatting(test_case['input']) \
          == test_case['output']

      # Ensure malformed inputs are caught
      self.assertRaises(TypeError, is_table_line_formatting, True)

  def test_remove_md_properties(self) -> None:
    """Ensure markdown properties are removed properly"""
    fp: str = path.join(self.td_dir, 'input-remove-md-properties.json')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      test_cases: list[dict] = load(file)
      assert test_cases

      for test_case in test_cases:
        assert remove_md_properties(test_case['input']) \
          == test_case['output']

      # Ensure malformed inputs are caught
      self.assertRaises(TypeError, remove_md_properties, True)
      self.assertRaises(ValueError, remove_md_properties, ['first', True])
      self.assertRaises(RuntimeError, remove_md_properties, '---\ntest: true')

  def test_string_to_date(self) -> None:
    """Ensure date strings are converted to dates properly"""
    fp: str = path.join(self.td_dir, 'input-string-to-date.json')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      test_cases: list[dict] = load(file)
      assert test_cases

      for test_case in test_cases:
        assert string_to_date(test_case['input']) \
          == date(
            year=test_case['output']['year'],
            month=test_case['output']['month'],
            day=test_case['output']['day']
          )

      # Ensure malformed inputs are caught
      self.assertRaises(TypeError, string_to_date, True)
      self.assertRaises(ValueError, string_to_date, 'October 3rd, 2026')
      self.assertRaises(RuntimeError, string_to_date, '26-01-01')
