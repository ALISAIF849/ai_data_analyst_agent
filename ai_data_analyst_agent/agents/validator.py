def validate_results(results: dict) -> bool:
    return (
        results.get("analysis") is not None and
        results.get("charts") and
        results.get("insights")
    )
