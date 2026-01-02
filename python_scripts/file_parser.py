import csv
from typing import List, Dict


def read_delimited(path: str, delimiter: str = ',') -> List[Dict[str, str]]:
    """Read a delimited file (CSV/TSV) and return list of rows as dicts.

    Returns empty list if file doesn't exist or is empty.
    """
    try:
        with open(path, newline='', encoding='utf-8') as fh:
            reader = csv.DictReader(fh, delimiter=delimiter)
            return [row for row in reader]
    except FileNotFoundError:
        return []


def extract_column(rows: List[Dict[str, str]], column: str) -> List[str]:
    """Return values for a column from parsed rows, skipping missing values."""
    return [r[column] for r in rows if column in r and r[column] != '']
