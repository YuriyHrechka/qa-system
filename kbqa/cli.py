import logging

import typer
from rich.logging import RichHandler

from kbqa.config import Settings

app = typer.Typer(
    help="Question answering assistant over a SQuAD 2.0 knowledge base.",
    no_args_is_help=True,
    add_completion=False,
)


@app.callback()
def main(ctx: typer.Context) -> None:
    settings = Settings()
    logging.basicConfig(
        level=settings.log_level,
        format="%(message)s",
        handlers=[RichHandler(show_path=False)],
    )
    ctx.obj = settings
