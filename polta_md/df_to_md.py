from polars import Config, DataFrame


@Config(
  tbl_formatting='ASCII_MARKDOWN',
  tbl_hide_column_data_types=True,
  tbl_hide_dataframe_shape=True  
)
def df_to_md(df: DataFrame) -> str:
  """Converts a DataFrame to a markdown table
  
  Args:
    df (DataFrame): the input DataFrame
  
  Returns:
    table (str): the resulting markdown table
  
  Raises:
    TypeError: df is not a DataFrame
  """
  # Param validation
  if not isinstance(df, DataFrame):
    raise TypeError(df)
  return str(df)
