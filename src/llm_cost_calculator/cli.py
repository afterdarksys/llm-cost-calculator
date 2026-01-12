"""CLI interface for llm-cost-calculator."""

import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from . import CostCalculator, __version__


console = Console()


def display_estimate(estimate, show_details=True):
    """Display cost estimate in a beautiful format."""
    console.print()
    console.print(Panel(
        f"[bold cyan]{estimate.provider} - {estimate.model}[/bold cyan]\n\n"
        f"💰 Total Cost: [bold green]${estimate.total_cost:.4f}[/bold green]\n"
        f"📊 Total Tokens: {estimate.total_tokens:,}\n\n"
        f"[dim]Input: {estimate.input_tokens:,} tokens = ${estimate.input_cost:.4f}[/dim]\n"
        f"[dim]Output: {estimate.output_tokens:,} tokens = ${estimate.output_cost:.4f}[/dim]",
        title="[bold]Cost Estimate[/bold]",
        box=box.ROUNDED
    ))


def display_comparison(estimates):
    """Display model comparison table."""
    console.print()
    table = Table(title="[bold cyan]💰 Model Cost Comparison[/bold cyan]", box=box.ROUNDED)
    table.add_column("Rank", justify="right", style="cyan")
    table.add_column("Provider", style="yellow")
    table.add_column("Model", style="cyan")
    table.add_column("Total Cost", justify="right", style="green")
    table.add_column("Input Cost", justify="right", style="dim")
    table.add_column("Output Cost", justify="right", style="dim")

    for i, est in enumerate(estimates, 1):
        rank_emoji = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, f"{i}.")
        table.add_row(
            rank_emoji,
            est.provider,
            est.model,
            f"${est.total_cost:.4f}",
            f"${est.input_cost:.4f}",
            f"${est.output_cost:.4f}"
        )

    console.print(table)


def display_monthly(monthly_data):
    """Display monthly cost estimate."""
    console.print()
    console.print(Panel(
        f"[bold cyan]{monthly_data['provider']} - {monthly_data['model']}[/bold cyan]\n\n"
        f"💰 Monthly Cost: [bold green]${monthly_data['total_cost']:.2f}[/bold green]\n"
        f"📅 Daily Cost: ${monthly_data['daily_cost']:.2f}\n"
        f"💵 Per Request: ${monthly_data['cost_per_request']:.4f}\n\n"
        f"📊 Usage:\n"
        f"  • {monthly_data['requests_per_day']:,} requests/day\n"
        f"  • {monthly_data['total_requests']:,} total requests\n"
        f"  • {monthly_data['avg_input_tokens']:,} avg input tokens\n"
        f"  • {monthly_data['avg_output_tokens']:,} avg output tokens\n"
        f"  • {monthly_data['total_tokens']:,} total tokens",
        title=f"[bold]Monthly Estimate ({monthly_data['period_days']} days)[/bold]",
        box=box.ROUNDED
    ))


def display_models(models, provider=None):
    """Display available models."""
    title = f"[bold cyan]Available Models - {provider}[/bold cyan]" if provider else "[bold cyan]Available Models[/bold cyan]"
    table = Table(title=title, box=box.ROUNDED)
    table.add_column("Provider", style="yellow")
    table.add_column("Model", style="cyan")
    table.add_column("Input $/1M", justify="right", style="green")
    table.add_column("Output $/1M", justify="right", style="green")
    table.add_column("Context", justify="right", style="dim")

    for model in models:
        table.add_row(
            model.provider,
            model.model,
            f"${model.input_cost_per_1m:.2f}",
            f"${model.output_cost_per_1m:.2f}",
            f"{model.context_window:,}"
        )

    console.print()
    console.print(table)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Calculate and estimate costs for LLM API calls",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  llm-cost gpt-4 1000 500              # Calculate cost for specific usage
  llm-cost --compare 1000 500          # Compare all models
  llm-cost --monthly gpt-4 100 1000 500  # Monthly estimate (100 req/day)
  llm-cost --list                      # List all models
  llm-cost --list --provider OpenAI    # List OpenAI models only
  llm-cost --cheapest 1000 500         # Find cheapest option
        """
    )

    parser.add_argument(
        'model',
        nargs='?',
        help='Model identifier (e.g., gpt-4, claude-3-opus)'
    )

    parser.add_argument(
        'input_tokens',
        nargs='?',
        type=int,
        help='Number of input tokens'
    )

    parser.add_argument(
        'output_tokens',
        nargs='?',
        type=int,
        help='Number of output tokens'
    )

    parser.add_argument(
        '--compare',
        action='store_true',
        help='Compare costs across all models'
    )

    parser.add_argument(
        '--monthly',
        type=int,
        metavar='REQUESTS_PER_DAY',
        help='Estimate monthly costs (requires model, requests/day, input, output)'
    )

    parser.add_argument(
        '--days',
        type=int,
        default=30,
        help='Number of days for monthly estimate (default: 30)'
    )

    parser.add_argument(
        '--list',
        action='store_true',
        help='List all available models'
    )

    parser.add_argument(
        '--provider',
        help='Filter by provider (use with --list or --compare)'
    )

    parser.add_argument(
        '--cheapest',
        action='store_true',
        help='Find the cheapest model for given usage'
    )

    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'llm-cost-calculator {__version__}'
    )

    args = parser.parse_args()

    calculator = CostCalculator()

    # List models
    if args.list:
        models = calculator.list_models(args.provider)
        display_models(models, args.provider)
        return

    # Validate required arguments for calculations
    if not args.compare and not args.list:
        if not args.model or args.input_tokens is None or args.output_tokens is None:
            parser.error("model, input_tokens, and output_tokens are required")

    # Compare models
    if args.compare:
        if args.input_tokens is None or args.output_tokens is None:
            parser.error("--compare requires input_tokens and output_tokens")

        console.print(f"\n[cyan]💰 Comparing costs for {args.input_tokens:,} input + {args.output_tokens:,} output tokens...[/cyan]")

        models = [m.model.lower().replace(' ', '-') for m in calculator.list_models(args.provider)]
        estimates = calculator.compare_models(args.input_tokens, args.output_tokens, models)
        display_comparison(estimates[:20])  # Show top 20

        cheapest = estimates[0]
        console.print(f"\n[green]✓ Cheapest option: {cheapest.provider} {cheapest.model} at ${cheapest.total_cost:.4f}[/green]\n")
        return

    # Find cheapest
    if args.cheapest:
        if args.input_tokens is None or args.output_tokens is None:
            parser.error("--cheapest requires input_tokens and output_tokens")

        cheapest = calculator.find_cheapest(args.input_tokens, args.output_tokens, args.provider)
        console.print(f"\n[cyan]🔍 Finding cheapest option for {args.input_tokens:,} input + {args.output_tokens:,} output tokens...[/cyan]")
        display_estimate(cheapest)
        return

    # Monthly estimate
    if args.monthly:
        monthly_data = calculator.estimate_monthly_cost(
            args.model,
            args.monthly,
            args.input_tokens,
            args.output_tokens,
            args.days
        )
        display_monthly(monthly_data)
        return

    # Single calculation
    try:
        estimate = calculator.calculate(args.model, args.input_tokens, args.output_tokens)
        display_estimate(estimate)
    except ValueError as e:
        console.print(f"\n[red]Error: {e}[/red]\n")
        console.print("[yellow]Use --list to see available models[/yellow]\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
