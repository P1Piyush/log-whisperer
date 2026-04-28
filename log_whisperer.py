import os
import sys
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.progress import track
from rich import box
import re

console = Console()

def parse_logs(file_path):
    """Basic log parser to extract ERROR and WARN lines."""
    errors = []
    warnings = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if 'ERROR' in line or 'FATAL' in line or 'Exception' in line:
                    errors.append(line.strip())
                elif 'WARN' in line:
                    warnings.append(line.strip())
    except Exception as e:
        console.print(f"[red]Error reading file {file_path}:[/] {e}")
        sys.exit(1)
        
    return errors, warnings

def mock_ai_analysis(errors):
    """Simulates AI sending logs to an LLM for summarization."""
    if not errors:
        return "No errors detected. System looks healthy! 🟢"
        
    # In a real implementation, this would call the Gemini or OpenAI API
    # e.g., prompt = f"Analyze these logs and suggest fixes: {errors[:5000]}"
    
    analysis = (
        "[bold red]Critical Findings:[/]\n"
        "1. Detected recurring connection timeouts pointing to a database bottleneck.\n"
        "2. NullReferenceExceptions found in the payment processing module.\n\n"
        "[bold green]Suggested Actions:[/]\n"
        "- Increase the DB connection pool size.\n"
        "- Add null-checks in `PaymentGateway.process()`.\n"
        "- Monitor the background worker queue latency."
    )
    return analysis

def main():
    parser = argparse.ArgumentParser(description="LogWhisperer - AI Log Analyzer")
    parser.add_argument("log_file", help="Path to the log file to analyze")
    parser.add_argument("--api-key", help="API Key for AI provider", default=os.getenv("AI_API_KEY"))
    args = parser.parse_args()

    console.print(Panel("[bold cyan]🔮 LogWhisperer AI Analysis[/]", box=box.DOUBLE_EDGE, expand=False))
    
    if not os.path.exists(args.log_file):
        console.print(f"[red]File not found:[/] {args.log_file}")
        sys.exit(1)

    with console.status(f"[bold yellow]Parsing {args.log_file}...", spinner="dots"):
        errors, warnings = parse_logs(args.log_file)
        
    console.print(f"📊 Found [red]{len(errors)} Errors[/] and [yellow]{len(warnings)} Warnings[/].\n")
    
    if errors:
        with console.status("[bold magenta]Sending data to AI for deep analysis...", spinner="bouncingBar"):
            analysis_result = mock_ai_analysis(errors)
            
        console.print(Panel(analysis_result, title="[bold]🤖 AI Insights[/]", border_style="magenta"))
    else:
        console.print("[green]No critical errors found to analyze. Great job![/]")

if __name__ == "__main__":
    main()
