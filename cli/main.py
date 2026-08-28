from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from futures_forwards_carry_roll.analytics import build_portfolio_carry_report
from futures_forwards_carry_roll.io import read_contracts, read_market, write_report

app = typer.Typer(add_completion=False)

@app.command("analyze")
def analyze_command(
    contracts: Path = typer.Option(..., exists=True),
    market: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    contracts_df = read_contracts(str(contracts))
    market_df = read_market(str(market))
    report = build_portfolio_carry_report(contracts_df, market_df)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_report(report, str(output))
    print(f"[green]Carry/roll report written to {output}[/green]")

if __name__ == "__main__":
    app()
