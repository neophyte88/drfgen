import typer

app = typer.Typer(add_completion=False)

@app.callback(invoke_without_command=True)
def main():
    typer.echo("hello from drfgen")

if __name__ == "__main__":
    app()
