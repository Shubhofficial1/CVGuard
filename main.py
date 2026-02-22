from extractor import extract_text_from_pdf, extract_section
from sections import academic_profile

ALL_HEADERS = [
    "ACADEMIC PROFILE",
    "ACADEMIC ACHIEVEMENTS",
    "WORK EXPERIENCE",
    "CERTIFICATIONS, INTERNSHIPS & PROJECTS",
    "POSITIONS OF RESPONSIBILITY",
    "EXTRA CURRICULAR ACTIVITIES"
]


def main():
    file_path = "resume.pdf"
    text = extract_text_from_pdf(file_path)

    # Extract Academic Profile Section
    academic_text = extract_section(
        text,
        "ACADEMIC PROFILE",
        ALL_HEADERS
    )

    if not academic_text:
        print("ACADEMIC PROFILE section not found.")
        return

    suggestions = academic_profile.validate(academic_text)
    print("\n--- Academic Profile Suggestions ---")
    if not suggestions:
        print("No issues detected.")
    else:
        for s in suggestions:
            print(s)


if __name__ == "__main__":
    main()
