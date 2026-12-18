from polars import DataFrame, DataType, Schema
from polars.datatypes import Date

from polta_md.utils import (
  extract_cells,
  is_table_line_formatting,
  remove_md_properties,
  string_to_date,
)


def md_to_df(table: str, schema: Schema | None = None,
             expect_headers: bool = True) -> DataFrame:
  """Converts a markdown-formatted table to a DataFrame

  Args:
    table (str): the markdown-formatted table
    schema (Schema | None): if applicable, a polars schema
    expect_headers (bool): indicates whether the table has headers
  
  Returns:
    df (DataFrame): the resulting DataFrame
  
  Raises:
    TypeError: input params are not the proper types
    RuntimeError: headers are not provided in schema or file
  """
  # Param validation
  if not isinstance(table, str):
    raise TypeError(table)
  if not isinstance(expect_headers, bool):
    raise TypeError(expect_headers)
  if not expect_headers and not schema:
    raise RuntimeError('Headers must be provided in schema or file')
  if schema is not None:
    if isinstance(schema, dict):
      if not all(isinstance(k, str) and isinstance(v, DataType) for k, v in schema.items()):
        raise TypeError(schema)
    elif not isinstance(schema, Schema):
        raise TypeError(schema)

  # Declare initial fields for DataFrame generation
  rows: list[dict] = []
  headers: list[str] = [] if not schema else list(schema.keys())
  file_headers_found: bool = False
  lines: list[str] = table.split('\n')

  # Remove any markdown proprties from input lines
  remove_md_properties(lines)

  # Execute main line loop
  while lines:
    # Get first line in lines
    line: str = lines.pop(0).strip()

    # If the line is just markdown formatting, skip
    if is_table_line_formatting(line):
      continue

    # If the line is the header row, extract headers
    if expect_headers and not file_headers_found:
      if not headers:
        headers = extract_cells(line)
      file_headers_found = True
      continue

    # If the line is a true row, extract cells
    row: dict[str] = {}
    cells: list[str] = extract_cells(line)
    for index, cell in enumerate(cells):
      row[headers[index]] = str(cell).strip()
      if schema and schema[headers[index]].is_(Date):
        row[headers[index]] = string_to_date(row[headers[index]])
    rows.append(row)

  # Build and return resulting DataFrame
  return DataFrame(rows, schema)
