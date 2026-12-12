import re
from typing import Dict, List, Any

# Regular expression to capture the emoji title and amount at the end of the line
_TITLE_AMOUNT_RE = re.compile(r"(?P<title>.+?)\s*•\s*(?P<amount>[\d,]+)\s*sats?$", re.UNICODE)

def _parse_tags(tag_str: str) -> List[str]:
    """Split a comma‑separated tag string into a list, stripping whitespace.

    Args:
        tag_str: String like "OPEN_BOUNTY,SIGNAL,SELF_POST_OPP".
    Returns:
        List of tags.
    """
    return [t.strip() for t in tag_str.split(',') if t.strip()]

def _parse_title_and_amount(title_field: str) -> Dict[str, Any]:
    """Extract a human readable title and numeric amount from the last column.

    The field usually looks like "🏈 Sunday Leaders Bounty • 2,100 sats".
    """
    match = _TITLE_AMOUNT_RE.search(title_field)
    if not match:
        # Fallback – return the whole field as title and amount = None
        return {"title": title_field.strip(), "amount": None}
    title = match.group('title').strip()
    # Remove commas from the amount and convert to int
    amount = int(match.group('amount').replace(',', ''))
    return {"title": title, "amount": amount}

def parse_bounty_line(line: str) -> Dict[str, Any]:
    """Parse a single TSV line from the SN bounty feed.

    The expected columns (based on the README and sample data) are:
        0  id
        1  user
        2  col3 (unused)
        3  col4 (unused)
        4  amount (numeric)
        5  col6 (unused)
        6  col7 (unused)
        7  col8 (unused)
        8  col9 (unused)
        9  tags (comma‑separated)
        10 title/amount description (emoji + text)

    The function is tolerant to missing columns and extra whitespace.
    """
    if not line:
        raise ValueError("Empty line cannot be parsed")

    parts = line.rstrip('\n').split('\t')
    if len(parts) < 11:
        raise ValueError(f"Expected at least 11 TSV columns, got {len(parts)}: {line}")

    bounty_id = parts[0].strip()
    user = parts[1].strip()
    # amount column (index 4) may contain commas – normalise it
    raw_amount = parts[4].replace(',', '').strip()
    try:
        amount = int(raw_amount)
    except ValueError:
        amount = None

    tags = _parse_tags(parts[9])
    title_info = _parse_title_and_amount(parts[10])

    result: Dict[str, Any] = {
        "id": bounty_id,
        "user": user,
        "amount": amount,
        "tags": tags,
        "title": title_info["title"],
        "parsed_amount": title_info["amount"],
    }
    return result

__all__ = ["parse_bounty_line"]