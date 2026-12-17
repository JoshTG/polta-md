from json import load
from os import path
from polars import DataFrame
from polars.datatypes import Int32, String
from unittest import TestCase

from polta_md.df_to_md import df_to_md


class TestDfToMd(TestCase):
  """Test cases for df_to_md()"""
  td_dir: str = path.join('tests', 'testing_data', 'df_to_md')
  input_path: str = path.join(td_dir, 'input.json')
  output_path: str = path.join(td_dir, 'output.md')
  df: DataFrame = DataFrame(
    data=load(open(input_path, 'r')),
    schema={
      'id': Int32(),
      'name': String(),
      'birth_date': String()
    }
  )
  expected_output: str = open(output_path, 'r').read()
  
  def test_df_to_md(self) -> None:
    """Ensures DataFrame converts correctly"""
    table: str = df_to_md(self.df)
    assert table == self.expected_output

    # Ensure malformed inputs are caught
    self.assertRaises(TypeError, df_to_md, True)
