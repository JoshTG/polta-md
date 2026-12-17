from datetime import date
from re import findall, match


def extract_cells(line: str) -> list[str]:
  """Converts a raw header line to a list of cell values
  
  Args:
    line (str): the line to evaluate
  
  Returns:
    cells (list[str]): the resulting cells
  
  Raises:
    TypeError: line is not a string
    ValueError: line lacks markdown table pipes
  """
  # Param validation
  if not isinstance(line, str):
    raise TypeError(line)
  if not line.strip().startswith('|'):
    raise ValueError(line)
  if not line.strip().endswith('|'):
    raise ValueError(line)

  # Remove outer pipes, split by inner pipes, and strip each cell
  return [c.strip() for c in line[1:-1].split(' | ')]

def is_table_line_formatting(line: str) -> bool:
  """Determines whether a table line is a formatting line 
  
  'Formatting line' means it is neither a header line nor a row
  
  Args:
    line (str): the line to evaluate
  
  Returns:
    is_table_line_formatting (bool): indicates whether the table line is a formatting line
  
  Raises:
    TypeError: line is not a string
  """
  # Param validation
  if not isinstance(line, str):
    raise TypeError(line)

  # Check whether the line is just table formatting
  return match(r'^[ \|\-\+\:]+$', line) is not None

def remove_md_properties(lines: str | list[str]) -> list[str]:
  """If a list of lines contains markdown properties, remove them

  Args:
    lines (list[str]): the lines representing a markdown file
  
  Returns:
    lines (list[str]): the lines with properties removed
  
  Raises:
    TypeError: lines is neither a string nor a list
    ValueError: lines does not wholly contain strings
    RuntimeError: the properties block is malformed
  """
  # Param validation
  if isinstance(lines, str):
    lines: list[str] = lines.split('\n')
  if not isinstance(lines, (str, list)):
    raise TypeError(lines)
  if not all(isinstance(line, str) for line in lines):
    raise ValueError(lines)

  # Pop starting lines that pertain to markdown properties
  if lines[0] == '---':
    lines.pop(0)
    # For every property in the block, just pop it
    while lines[0] != '---':
      lines.pop(0)
      # If the properties block never closes, break
      if not lines:
        raise RuntimeError(lines)
    lines.pop(0)

  # Return remaining markdown lines
  return lines

def string_to_date(value: str) -> date:
  """Converts a formatted date string to a Python date object

  Examples of supported formats:
    -> 2026-01-01
    -> 2026/01/01
    -> 2026-1-1
    -> 2026/1/1
    -> 1/1/2026
    -> 1-1-2026
  
  Args:
    value (str): the value to convert
  
  Returns:
    value (date): the converted value as a date
  
  Raises:
    TypeError: value is not a string
    ValueError: value is a malformed date string
  """
  # Param validation
  if not isinstance(value, str):
    raise TypeError(value)
  if match(r'^[0-9]{1,4}(\-|/)[0-9]{1,2}(\-|/)[0-9]{1,4}$', value) is None:
    raise ValueError(value)

  # Iterate int groups and discern date segments
  year, month, day = None, None, None
  for value in findall(r'[0-9]{1,4}', value):
    if len(value) == 4:
      year = value
    elif not month:
      month = value
    else:
      day = value

  # Ensure every date segment has been found
  if any(x is None for x in [year, month, day]):
    raise RuntimeError(value)

  # Convert and return date object
  return date(int(year), int(month), int(day))
