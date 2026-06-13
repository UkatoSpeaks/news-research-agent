from typing import TypedDict, List


class ResearchState(TypedDict):
    query: str
    search_results: List[dict]
    summary: str
    report: str