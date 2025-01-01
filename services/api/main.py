import click


@click.command()
def cli() -> None:
    """Entry point — imports click (used); requests stays declared-but-unused."""
    click.echo("hello from the app fixture")


if __name__ == "__main__":
    cli()
