import operator
import re

import pandas as pd

# Defined at module level to avoid recreation on each function call
OPERATIONS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
}


def is_valid_label(label: str) -> bool:
    """
    Returns True if label contains only letters and underscores.
    """
    return bool(re.fullmatch(r'[a-zA-Z_]+', label))


def parse_role(role: str) -> tuple[str, str, str] | None:
    """
    Parse role expression into (first_column, op, second_column).
    Returns None if the expression is invalid.
    """
    role = role.strip()

    for op in OPERATIONS:
        if op in role:
            parts = role.split(op)
            if len(parts) == 2:
                first_column = parts[0].strip()
                second_column = parts[1].strip()
                return first_column, op, second_column

    return None


def are_columns_valid(
        df: pd.DataFrame,
        first_column: str,
        second_column: str
        ) -> bool:
    """
    Return True if both columns exist in the DataFrame and have valid labels.
    """
    return (
        is_valid_label(first_column) and
        is_valid_label(second_column) and
        first_column in df.columns and
        second_column in df.columns
    )


def compute_virtual_column(
    df: pd.DataFrame, first_column: str, op: str, second_column: str
) -> pd.Series:
    """
    Compute and return the virtual column values based on the operator.
    """
    return OPERATIONS[op](df[first_column], df[second_column])


def add_virtual_column(
    df: pd.DataFrame, role: str, new_column: str
) -> pd.DataFrame:
    """
    Add a virtual column to the DataFrame based on a mathematical expression.

    Args:
        df: Any pandas DataFrame.
        role: Mathematical expression defining how to compute the values
          for the virtual column (e.g. first_column - second_column).
        new_column: Name of the new virtual column to be added.

    Returns:
        New DataFrame with the virtual column, or empty DataFrame if invalid
    """
    if not is_valid_label(new_column):
        return pd.DataFrame()

    parsed = parse_role(role)
    if parsed is None:
        return pd.DataFrame()

    first_column, op, second_column = parsed

    if not are_columns_valid(df, first_column, second_column):
        return pd.DataFrame()

    result = df.copy()
    result[new_column] = compute_virtual_column(
        df,
        first_column,
        op,
        second_column
    )
    return result
