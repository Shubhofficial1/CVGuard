import pdfplumber


def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_section(text, section_header, all_headers):
    start_index = text.find(section_header)
    if start_index == -1:
        return ""
    section_text = text[start_index + len(section_header):]
    for header in all_headers:
        if header != section_header:
            stop_index = section_text.find(header)
            if stop_index != -1:
                section_text = section_text[:stop_index]
                break
    return section_text.strip()
