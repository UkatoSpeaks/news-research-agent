from pathlib import Path


def report_node(state):

    report = f"""
# News Research Report

## Topic

{state['query']}

## Research Summary

{state['summary']}
"""

    Path("outputs").mkdir(exist_ok=True)

    with open(
        "outputs/report.md",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(report)

    return {
        "report": report
    }