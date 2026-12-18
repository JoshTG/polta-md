from datetime import date
from os import path
from typing import Any
from unittest import TestCase

from polars import DataFrame, DataType, Schema
from polars.datatypes import Date, Int32, String

from polta_md.md_to_df import md_to_df


class TestMdToDf(TestCase):
  """Test cases for md_to_df()"""
  td_dir: str = path.join('tests', 'testing_data', 'md_to_df')

  output_schema_rows: list[dict[str, Any]]
  output_schemaless_rows: list[dict[str, str]]
  output_schema: dict[str, DataType]
  df_schema: DataFrame
  df_schemaless: DataFrame
  
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    self.output_schema_rows = [
      {'title': 'TEST', 'isbn': 1234, 'purchase_date': date(2025, 1, 1)},
      {'title': 'TEST2', 'isbn': 3456, 'purchase_date': date(2026, 1, 1)}
    ]
    self.output_schemaless_rows: list[dict] = [
      {'title': 'TEST', 'isbn': '1234', 'purchase_date': '2025-01-01'},
      {'title': 'TEST2', 'isbn': '3456', 'purchase_date': '2026-01-01'}
    ]
    self.output_schema: dict[str, DataType] = {
      'title': String(),
      'isbn': Int32(),
      'purchase_date': Date()
    }
    self.df_schema: DataFrame = DataFrame(
      data=self.output_schema_rows,
      schema=self.output_schema
    )
    self.df_schemaless: DataFrame = DataFrame(
      data=self.output_schemaless_rows
    )

  def test_no_headers(self) -> None:
    """Ensure tables without headers can be converted"""
    fp: str = path.join(self.td_dir, 'input-no-headers.md')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      table: str = file.read()
      assert table is not None

      output_df: DataFrame = md_to_df(
        table=table,
        schema=Schema(self.output_schema),
        expect_headers=False
      )
      assert output_df.to_dicts() == self.df_schema.to_dicts()

  def test_empty_table_converts(self) -> None:
    """Ensure an empty table returns an empty DataFrame"""
    df: DataFrame = md_to_df('||')
    assert isinstance(df, DataFrame)
    assert df.is_empty()
    assert df.columns == []

  def test_standard_schemaless(self) -> None:
    """Ensure a standard table can be converted"""
    fp: str = path.join(self.td_dir, 'input-standard.md')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      table: str = file.read()
      assert table is not None

      output_df: DataFrame = md_to_df(table)
      assert output_df.to_dicts() == self.df_schemaless.to_dicts()

  def test_standard_with_schema(self) -> None:
    """Ensure a standard schema-enforced table can be converted"""
    fp: str = path.join(self.td_dir, 'input-standard.md')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      table: str = file.read()
      assert table is not None

      output_df: DataFrame = md_to_df(table)
      assert output_df.to_dicts() == self.df_schemaless.to_dicts()

  def test_with_properties(self) -> None:
    """Ensure a table with file properties can be converted"""
    fp: str = path.join(self.td_dir, 'input-with-properties.md')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      table: str = file.read()
      assert table is not None

      output_df: DataFrame = md_to_df(table)
      assert output_df.to_dicts() == self.df_schemaless.to_dicts()

  def test_param_validation(self) -> None:
    """Ensure input parameters are validated correctly"""
    fp: str = path.join(self.td_dir, 'input-standard.md')
    assert path.exists(fp)

    with open(fp, 'r') as file:
      table: str = file.read()
      assert table is not None

      # Ensure we catch cases where no headers are extracted
      self.assertRaises(RuntimeError, md_to_df, table, None, False)

      # Ensure we catch type errors
      self.assertRaises(TypeError, md_to_df, True)
      self.assertRaises(TypeError, md_to_df, '', True)
      self.assertRaises(TypeError, md_to_df, '', {'test': 'test'})
      self.assertRaises(TypeError, md_to_df, '', {}, '')