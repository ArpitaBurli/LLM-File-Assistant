from pathlib import Path
from datetime import datetime

from pypdf import PdfReader
from docx import Document

def read_file(filepath: str) -> dict:

    path = Path(filepath)

    # Step 1: Check whether file exists
    if not path.exists():
        return {
            "success": False,
            "error": "File not found"
        }

    # Step 2: Identify file extension
    extension = path.suffix.lower()

    # Step 3: Read based on file type
    if extension == ".pdf":
        reader = PdfReader(path)
        content = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif extension == ".docx":
        document = Document(path)
        content = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    elif extension == ".txt":
        content = path.read_text(encoding="utf-8")

    else:
        return {
            "success": False,
            "error": "Unsupported file format"
        }
    return {
        "success": True,
        "content": content,
        "metadata": {
            "name": path.name,
            "size_bytes": path.stat().st_size,
            "modified_at": datetime.fromtimestamp(
                path.stat().st_mtime
            ).isoformat()
        }
    }
def list_files(directory: str, extension: str = None) -> list:

    folder = Path(directory)

    if not folder.exists():
        return []

    if not folder.is_dir():
        return []

    files = []

    for file in folder.iterdir():

        if file.is_file():

            if extension is None or file.suffix.lower() == extension.lower():

                files.append({
                    "name": file.name,
                    "size_bytes": file.stat().st_size,
                    "modified_at": datetime.fromtimestamp(
                        file.stat().st_mtime
                    ).isoformat()
                })

    return files

def write_file(filepath: str, content: str) -> dict:

    path = Path(filepath)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        return {
            "success": True,
            "message": "File written successfully",
            "filepath": str(path)
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }

def search_in_file(filepath: str, keyword: str) -> dict:

    result = read_file(filepath)

    if not result["success"]:
        return result

    content = result["content"]

    lines = content.splitlines()

    matches = []

    for index, line in enumerate(lines):

        if keyword.lower() in line.lower():

            context = {
                "line_number": index + 1,
                "matched_line": line,
                "previous_line": lines[index - 1] if index > 0 else None,
                "next_line": lines[index + 1] if index < len(lines) - 1 else None
            }

            matches.append(context)

    return {
        "success": True,
        "keyword": keyword,
        "total_matches": len(matches),
        "matches": matches
    }    