from docx import Document


def extract_text_from_docx(docx_path: str) -> str:
    """
    Extract text from all paragraphs (and table cells) of a .docx file.
    """
    document = Document(docx_path)

    parts = [p.text for p in document.paragraphs if p.text]

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text:
                    parts.append(cell.text)

    return "\n".join(parts)
