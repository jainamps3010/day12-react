# Nexcred Solutions
# Tool: NCLT Case Checker
# Version: 1.0
# Purpose: Guide systematic NCLT verification for 29A reports

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
import json
import datetime
import os

console = Console()

CRITICAL_SECTIONS = {
    "43": "Preferential Transaction — Director paid a related party before default",
    "45": "Undervalued Transaction — Asset sold below market price",
    "50": "Extortionate Credit — Abusive loan terms used to drain company",
    "66": "Fraudulent Trading — Director ran business to defraud creditors",
    "67": "Wrongful Trading — Continued business knowing insolvency was inevitable",
    "29A": "Section 29A Disqualification — Named in prior eligibility violation"
}

def show_header():
    console.print(Panel(
        "[bold cyan]NEXCRED SOLUTIONS[/bold cyan]\n"
        "NCLT Case Verification Module\n"
        "Section 29A Deep Screening",
        style="cyan"
    ))

def explain_sections():
    console.print("\n[bold yellow]CRITICAL SECTIONS TO CHECK ON NCLT:[/bold yellow]\n")
    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Section", style="cyan", width=10)
    table.add_column("What It Means", style="white", width=60)

    for section, meaning in CRITICAL_SECTIONS.items():
        table.add_row(f"Sec {section}", meaning)

    console.print(table)
    console.print("\n[dim]Go to: nclt.gov.in → Case Status → Search by Party Name[/dim]\n")

def check_director_nclt(director_name):
    console.print(f"\n[bold yellow]NCLT CHECK: {director_name}[/bold yellow]")
    console.print(f"[dim]Search this name on nclt.gov.in → Case Status[/dim]\n")

    cases_found = input(f"  How many NCLT cases found for {director_name}? (enter 0 if none): ").strip()

    try:
        num_cases = int(cases_found)
    except:
        num_cases = 0

    if num_cases == 0:
        return {
            "director": director_name,
            "nclt_cases": 0,
            "critical_sections": [],
            "nclt_risk": "LOW",
            "details": []
        }

    console.print(f"\n  [yellow]Found {num_cases} cases. Recording details...[/yellow]")

    case_details = []
    critical_hits = []

    for i in range(num_cases):
        console.print(f"\n  [cyan]Case {i+1} of {num_cases}:[/cyan]")
        case_no = input("    Case number: ").strip()
        case_type = input("    Case type (CP/MA/IA/other): ").strip()

        console.print("    Which critical sections are mentioned?")
        console.print("    [dim](Enter section numbers separated by comma, or 'none')[/dim]")
        console.print("    [dim]Options: 43, 45, 50, 66, 67, 29A[/dim]")
        sections_input = input("    Sections: ").strip()

        sections_found = []
        if sections_input.lower() != 'none':
            sections_found = [s.strip() for s in sections_input.split(',')]
            critical_hits.extend(sections_found)

        status = input("    Case status (Pending/Disposed/Decided against director): ").strip()
        year = input("    Year of filing: ").strip()

        case_details.append({
            "case_number": case_no,
            "type": case_type,
            "sections": sections_found,
            "status": status,
            "year": year
        })

    # Determine NCLT risk level
    critical_section_hits = [s for s in critical_hits if s in ['66', '67', '29A']]
    serious_section_hits = [s for s in critical_hits if s in ['43', '45', '50']]

    if critical_section_hits:
        nclt_risk = "CRITICAL"
    elif serious_section_hits:
        nclt_risk = "HIGH"
    elif num_cases > 0:
        nclt_risk = "MEDIUM"
    else:
        nclt_risk = "LOW"

    return {
        "director": director_name,
        "nclt_cases": num_cases,
        "critical_sections": list(set(critical_hits)),
        "nclt_risk": nclt_risk,
        "details": case_details
    }

def display_nclt_summary(results, company_name):
    console.print(f"\n\n[bold cyan]{'='*60}[/bold cyan]")
    console.print(f"[bold cyan]NCLT VERIFICATION SUMMARY — {company_name}[/bold cyan]")
    console.print(f"[bold cyan]{'='*60}[/bold cyan]\n")

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Director", style="white", width=25)
    table.add_column("NCLT Cases", style="white", width=12)
    table.add_column("Critical Sections", style="white", width=20)
    table.add_column("Risk Level", style="white", width=12)

    for r in results:
        risk = r['nclt_risk']
        risk_color = {
            "CRITICAL": "red",
            "HIGH": "red",
            "MEDIUM": "yellow",
            "LOW": "green"
        }.get(risk, "white")

        sections_display = ", ".join(r['critical_sections']) if r['critical_sections'] else "None"

        table.add_row(
            r['director'],
            str(r['nclt_cases']),
            sections_display,
            f"[{risk_color}]{risk}[/{risk_color}]"
        )

    console.print(table)

def save_nclt_results(results, company_name):
    output = {
        "company_name": company_name,
        "nclt_check_date": str(datetime.date.today()),
        "checked_by": "Nexcred Solutions",
        "directors": results
    }

    folder = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/02_REPORTS/sample reports"
    os.makedirs(folder, exist_ok=True)

    filename = f"{folder}/NCLT_{company_name.replace(' ', '_')}_{datetime.date.today()}.json"

    with open(filename, 'w') as f:
        json.dump(output, f, indent=4)

    console.print(f"\n[green]NCLT results saved to: {filename}[/green]")
    return filename

def main():
    show_header()
    explain_sections()

    company_name = input("\nEnter company name you are checking: ").strip()

    console.print("\nHow many directors do you want to NCLT-check?")
    num_directors = int(input("Number: ").strip())

    directors = []
    for i in range(num_directors):
        name = input(f"Director {i+1} name: ").strip()
        directors.append(name)

    results = []
    for director in directors:
        result = check_director_nclt(director)
        results.append(result)

    display_nclt_summary(results, company_name)
    save_nclt_results(results, company_name)

    console.print("\n[bold cyan]NCLT check complete. Use this data to strengthen your 29A report.[/bold cyan]\n")

if __name__ == "__main__":
    main()
