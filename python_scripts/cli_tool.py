# ...existing code...
import click
from .file_parser import read_delimited, extract_column
from typing import Any, List

@click.group()
def cli():
    pass


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
@click.option("--column", "-c", default=None, help="Column name or zero-based index to extract")
def show_column(path, delimiter, column: str | None = None):
    """Print parsed rows from a delimited file. If --column is given, print only that column."""
    rows = list(read_delimited(path, delimiter))
    if column is None:
        for r in rows:
            click.echo(str(r))
    else:
        for val in extract_column(rows, column):
            click.echo(str(val))


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
def count_rows(path, delimiter):
    """Print the number of rows in the file."""
    rows = list(read_delimited(path, delimiter))
    click.echo(str(len(rows)))


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
@click.option("--n", "-n", type=int, default=5, help="Number of rows to show")
def head(path, delimiter, n: int):
    """Show the first n rows."""
    rows = list(read_delimited(path, delimiter))
    for r in rows[:n]:
        click.echo(str(r))


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
@click.option("--n", "-n", type=int, default=5, help="Number of rows to show")
def tail(path, delimiter, n: int):
    """Show the last n rows."""
    rows = list(read_delimited(path, delimiter))
    for r in rows[-n:]:
        click.echo(str(r))


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
@click.option("--column", "-c", required=True, help="Column name or zero-based index to extract")
def column(path, delimiter, column: str):
    """Print values of a single column."""
    rows = list(read_delimited(path, delimiter))
    for val in extract_column(rows, column):
        click.echo(str(val))


@cli.command()
@click.option("--name", default="world", help="Name to greet")
def greet(name):
    """Simple greet command."""
    click.echo(f"hello {name}")


if __name__ == "__main__":
    cli()
# ...existing code...