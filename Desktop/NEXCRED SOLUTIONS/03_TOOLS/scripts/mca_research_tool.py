# Nexcred Solutions
# Tool: MCA Director Research Assistant
# Version: 1.0
# Purpose: Systematic MCA research for Section 29A due diligence

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint
import datetime
import json
import os

console = Console()

def show_header():
    console.print(Panel(
        "[bold cyan]NEXCRED SOLUTIONS[/bold cyan]\n"
        "MCA Director Research Assistant v1.0\n"
        "Section 29A Due Diligence Tool",
        style="cyan"
    ))

def get_director_info(director_name):
    console.print(f"\n[bold yellow]RESEARCHING: {director_name}[/bold yellow]")
    console.print("[dim]Go to: mca.gov.in → MCA Services → Master Data → View Director Master Data[/dim]")
    console.print("[dim]Search the name above and fill in the answers below[/dim]\n")

    # Collect DIN
    din = input("  Enter DIN number (or 'not found' if not found): ").strip()

    if din.lower() == 'not found':
        return {
            "name": director_name,
            "din": "NOT FOUND",
            "status": "UNABLE TO VERIFY",
            "companies": [],
            "disqualified": "UNKNOWN",
            "red_flags": ["Director not found on MCA"],
            "eligibility_29a": "REQUIRES MANUAL VERIFICATION"
        }

    # Collect disqualification status
    console.print("\n  Is this director marked as DISQUALIFIED on MCA?")
    console.print("  [dim](Look for red 'Disqualified' text on their profile)[/dim]")
    disqualified_input = input("  Enter yes/no: ").strip().lower()
    disqualified = True if disqualified_input == 'yes' else False

    # Collect companies
    console.print("\n  How many companies is this director currently associated with?")
    num_companies = int(input("  Enter number: ").strip())

    companies = []
    defaulting_found = False

    for i in range(num_companies):
        console.print(f"\n  [cyan]Company {i+1} of {num_companies}[/cyan]")
        comp_name = input("    Company name: ").strip()
        comp_status = input("    Company status (Active/Strike Off/Under Liquidation/Dissolved): ").strip()
        comp_cin = input("    CIN: ").strip()

        is_defaulting = comp_status.lower() in [
            'strike off', 'under liquidation', 'dissolved'
        ]

        if is_defaulting:
            defaulting_found = True

        companies.append({
            "name": comp_name,
            "cin": comp_cin,
            "status": comp_status,
            "is_defaulting": is_defaulting
        })

    # Determine red flags
    red_flags = []
    if disqualified:
        red_flags.append("Director is DISQUALIFIED under MCA")
    if defaulting_found:
        red_flags.append("Associated with Strike Off or Liquidated companies")
    if num_companies > 10:
        red_flags.append(f"Director of {num_companies} companies — unusually high")
    if num_companies == 0:
        red_flags.append("No active company associations found — suspicious")

    # Determine 29A eligibility
    if disqualified or defaulting_found:
        eligibility = "INELIGIBLE — RED FLAG FOUND"
    elif len(red_flags) > 0:
        eligibility = "REQUIRES DEEPER INVESTIGATION"
    else:
        eligibility = "PRELIMINARY PASS — No red flags at this stage"

    return {
        "name": director_name,
        "din": din,
        "status": "FOUND",
        "companies": companies,
        "disqualified": disqualified,
        "red_flags": red_flags,
        "eligibility_29a": eligibility
    }

def display_summary(results, company_name):
    console.print(f"\n\n[bold cyan]{'='*60}[/bold cyan]")
    console.print(f"[bold cyan]NEXCRED SOLUTIONS — 29A SCREENING SUMMARY[/bold cyan]")
    console.print(f"[bold cyan]Subject Company: {company_name}[/bold cyan]")
    console.print(f"[bold cyan]Date: {datetime.date.today()}[/bold cyan]")
    console.print(f"[bold cyan]{'='*60}[/bold cyan]\n")

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Director Name", style="white", width=25)
    table.add_column("DIN", style="white", width=12)
    table.add_column("Companies", style="white", width=10)
    table.add_column("29A Status", style="white", width=30)

    overall_risk = "LOW"

    for r in results:
        num_cos = len(r['companies'])
        status_color = "green"
        if "INELIGIBLE" in r['eligibility_29a']:
            status_color = "red"
            overall_risk = "HIGH"
        elif "INVESTIGATION" in r['eligibility_29a']:
            status_color = "yellow"
            if overall_risk != "HIGH":
                overall_risk = "MEDIUM"

        table.add_row(
            r['name'],
            r['din'],
            str(num_cos),
            f"[{status_color}]{r['eligibility_29a']}[/{status_color}]"
        )

    console.print(table)

    console.print(f"\n[bold]OVERALL RISK ASSESSMENT: ", end="")
    if overall_risk == "HIGH":
        console.print("[bold red]HIGH RISK — Potential 29A Violation Found[/bold red]")
    elif overall_risk == "MEDIUM":
        console.print("[bold yellow]MEDIUM RISK — Deeper Investigation Required[/bold yellow]")
    else:
        console.print("[bold green]LOW RISK — No red flags at preliminary stage[/bold green]")

    console.print("\n[bold]RED FLAGS SUMMARY:[/bold]")
    flag_found = False
    for r in results:
        if r['red_flags']:
            flag_found = True
            console.print(f"\n  [yellow]{r['name']}:[/yellow]")
            for flag in r['red_flags']:
                console.print(f"    [red]⚠ {flag}[/red]")

    if not flag_found:
        console.print("  [green]No red flags identified at preliminary screening stage[/green]")

    console.print(f"\n[dim]Disclaimer: This is a preliminary screening based on publicly available MCA data only. Full 29A compliance requires additional verification through CIBIL, NCLT, and premium databases.[/dim]")

    return overall_risk

def save_results(results, company_name, overall_risk):
    output = {
        "company_name": company_name,
        "screening_date": str(datetime.date.today()),
        "screened_by": "Nexcred Solutions",
        "overall_risk": overall_risk,
        "directors": results
    }
    filename = f"/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/02_REPORTS/sample reports/29A_{company_name.replace(' ', '_')}_{datetime.date.today()}.json"

    os.makedirs("/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/02_REPORTS/sample reports", exist_ok=True)

    with open(filename, 'w') as f:
        json.dump(output, f, indent=4)

    console.print(f"\n[green]Results saved to: {filename}[/green]")

def main():
    show_header()

    console.print("\n[bold]Enter the company you are screening:[/bold]")
    company_name = input("Company name: ").strip()

    console.print("\n[bold]How many directors do you want to screen?[/bold]")
    num_directors = int(input("Number: ").strip())

    directors = []
    for i in range(num_directors):
        name = input(f"Enter director {i+1} name: ").strip()
        directors.append(name)

    results = []
    for director in directors:
        result = get_director_info(director)
        results.append(result)

    overall_risk = display_summary(results, company_name)
    save_results(results, company_name, overall_risk)

    console.print("\n[bold cyan]Screening complete. Come back to Nexcred for Day 33.[/bold cyan]\n")

if __name__ == "__main__":
    main()


### Step 4 — Run It on a Practice Case (45 minutes)

