import typer
from graph import build_graph
from state import EmailState
 
app = typer.Typer(help="Agentic Email Workflow CLI")
 
@app.command()
def run(
    email: str = typer.Option(
        ..., "--email", "-e", help="Paste the email content"
    )
):
    """
    Upload an email and get agentic workflow output
    """
    graph = build_graph()
    state = EmailState(raw_email=email)
 
    final_state = graph.invoke(state)
 
    typer.echo("\n--- FINAL OUTPUT ---")
    typer.echo(final_state.result)
 
 
if __name__ == "__main__":
    app()