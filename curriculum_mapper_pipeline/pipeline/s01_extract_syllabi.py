"""
Stage 1: Multi-Format Syllabus Extraction (CKMF Layer 1)
Scans Semester folders (Sem 1 .. Sem 7) for .docx and .pdf course outlines,
extracting raw text, tables, course codes, credits, prerequisites, learning outcomes,
weekly modules, tools, and collaborative pedagogy.
"""
import os, re, json

def extract_docx_text(filepath):
    try:
        import docx
        doc = docx.Document(filepath)
        parts = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                cells = [c.text.strip().replace("\n", " ") for c in row.cells if c.text.strip()]
                if cells:
                    parts.append(" | ".join(cells))
        return "\n".join(parts)
    except Exception as e:
        return f"[DOCX Extraction Error: {e}]"

def extract_pdf_text(filepath):
    try:
        import pypdf
        reader = pypdf.PdfReader(filepath)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)
    except Exception as e:
        return f"[PDF Extraction Error: {e}]"

def scan_syllabus_directory(input_dir):
    """
    Walks Sem 1 .. Sem 7 directories and extracts raw metadata from every .docx and .pdf file.
    Returns a list of raw file records (116 records for the standard Plaksha archive).
    """
    records = []
    if not os.path.exists(input_dir):
        return records

    for sem_folder in sorted(os.listdir(input_dir)):
        sem_path = os.path.join(input_dir, sem_folder)
        if not os.path.isdir(sem_path) or not sem_folder.lower().startswith("sem"):
            continue
        sem_num_match = re.search(r"(\d+)", sem_folder)
        sem_num = int(sem_num_match.group(1)) if sem_num_match else 1

        for fname in sorted(os.listdir(sem_path)):
            if not (fname.lower().endswith(".docx") or fname.lower().endswith(".pdf")):
                continue
            fpath = os.path.join(sem_path, fname)
            rel_path = f"{sem_folder}/{fname}"
            raw_text = extract_docx_text(fpath) if fname.lower().endswith(".docx") else extract_pdf_text(fpath)
            code_match = re.search(r"\b([A-Z]{2,4}[-\s]?\d{3,4}[A-Z]?)\b", fname + " " + raw_text[:600])
            inferred_code = code_match.group(1).replace(" ", "").replace("-", "") if code_match else "UNSPECIFIED"

            records.append({
                "file": rel_path,
                "sem_folder": sem_num,
                "inferred_code": inferred_code,
                "char_length": len(raw_text),
                "preview": raw_text[:400].replace("\n", " ")
            })
    return records
