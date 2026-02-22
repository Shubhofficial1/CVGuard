import re

STANDARD_DEGREES = [
    "B.Arch.",
    "B.A.",
    "B.A.(H)",
    "B.B.A.",
    "B.B.M.",
    "B.B.S.",
    "B.Com.",
    "B.Com.(H)",
    "B.C.A",
    "B.D.S.",
    "B.Des.",
    "B.E.",
    "B.E.(H)",
    "B.F.Tech.",
    "B.M.S.",
    "M.B.B.S.",
    "B.Pharm.",
    "B.Plan.",
    "B.Sc.",
    "B.Sc.(H)",
    "B.S. & M.S.",
    "B.Tech.",
    "B.Tech.(H)",
    "B.Tech. & M.Tech.",
    "CA",
    "CS",
    "M.A.",
    "M.Com.",
    "M.Sc./M.S.",
    "M.S.(Int)",
    "M.Sc.Tech.(Int)",
    "M.Tech.",
    "PGD"
]


def split_entries(section_text):
    lines = section_text.split("\n")
    entries = []
    for line in lines:
        clean_line = line.strip()
        if len(clean_line) > 5:
            entries.append(clean_line)
    return entries


def check_degree_format(entry):
    for degree in STANDARD_DEGREES:
        if degree in entry:
            return None
    if "bachelor" in entry.lower() or "master" in entry.lower():
        return "Use standardized degree abbreviation (e.g., B.Tech., M.Sc.)."
    return None


def check_gpa_format(entry):
    if re.search(r'\d+\.\d{2}/\d+\.\d{2}', entry):
        return None
    if re.search(r'\d+\.\d{2}%', entry):
        return None
    if "%" in entry or "gpa" in entry.lower():
        return "GPA/Percentage must be up to two decimal points (e.g., 8.50/10.00 or 85.00%)."
    return None


def check_duration_format(entry):
    # Case 1: Detect incorrect YYYY-YYYY format
    if re.search(r'\b\d{4}\s*-\s*\d{4}\b', entry):
        return "Duration must be in YYYY-YY format (e.g., 2020-23)."

    # Case 2: Match correct format with optional spaces
    match = re.search(r'\b(\d{4})\s*-\s*(\d{2})\b', entry)
    if not match:
        return "Academic entry must contain duration in YYYY-YY format (e.g., 2020-23)."

    start_year = int(match.group(1))
    end_year_short = match.group(2)

    # Validate realistic start year range
    if start_year < 1900 or start_year > 2099:
        return "Invalid start year in duration."

    # Construct short end year to full year
    century_prefix = str(start_year)[:2]
    full_end_year = int(century_prefix + end_year_short)

    # If reconstructed year becomes earlier than start, adjust century forward
    if full_end_year < start_year:
        full_end_year = int(str(start_year + 100)[:2] + end_year_short)

    # Logical validation
    if full_end_year < start_year:
        return "End year cannot be earlier than start year."

    # Prevent unrealistic long duration (>10 years for academic)
    if full_end_year - start_year > 10:
        return "Duration appears unrealistic for academic program."
    return None


def check_school_format(entry):
    if "school" in entry.lower():
        if "," not in entry or "(" not in entry or ")" not in entry:
            return "School format must be: School Name, City (Board)."
    return None


def validate(section_text):
    suggestions = []
    entries = split_entries(section_text)
    for idx, entry in enumerate(entries):
        checks = [
            check_degree_format(entry),
            check_gpa_format(entry),
            check_duration_format(entry),
            check_school_format(entry)
        ]

        for check in checks:
            if check:
                suggestions.append(f"Entry {idx+1}: {check}")
    return suggestions
