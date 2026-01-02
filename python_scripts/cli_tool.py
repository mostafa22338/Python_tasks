import click
from .file_parser import read_delimited, extract_column


@click.group()
def cli():
    pass


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--delimiter", "-d", default=",", help="Delimiter")
def show_column(path, delimiter, column: str = None):
    """Print parsed rows from a delimited file."""
    rows = read_delimited(path, delimiter)
    for r in rows:
        click.echo(str(r))


@cli.command()
@click.option("--name", default="world", help="Name to greet")
def greet(name):
    """Simple greet command."""
    click.echo(f"hello {name}")


if __name__ == "__main__":
    cli()
