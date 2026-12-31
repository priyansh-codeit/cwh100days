"""Day 82 · PDF merger solution

Append documents in the requested order. Read the result back to verify the page count.

Try it: Reverse the --demo input list and compare the page widths.
"""

from io import BytesIO
from pypdf import PdfReader, PdfWriter


def sample(width):
    stream = BytesIO()
    writer = PdfWriter()
    writer.add_blank_page(width=width, height=400)
    writer.write(stream)
    stream.seek(0)
    return stream


def merge(sources, destination):
    writer = PdfWriter()
    for source in sources:
        writer.append(source)
    writer.write(destination)


from pathlib import Path
from pypdf.errors import PyPdfError


def merge_files(paths, target):
    if len(paths) < 2:
        raise ValueError("Choose at least two PDFs")
    if target.suffix.lower() != ".pdf":
        raise ValueError("Output must end in .pdf")
    buffer = BytesIO()
    merge([str(path) for path in paths], buffer)
    pages = len(PdfReader(buffer).pages)
    with target.open("xb") as file:
        file.write(buffer.getvalue())
    return pages


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--demo"]:
        output = BytesIO()
        merge([sample(300), sample(500)], output)
        print([float(page.mediabox.width) for page in PdfReader(output).pages])
    else:
        paths = []
        while path := input("PDF path in merge order (Enter to finish): ").strip():
            paths.append(Path(path).expanduser())
        target = Path(input("New PDF path: ").strip()).expanduser()
        try:
            print("Pages written:", merge_files(paths, target))
        except (OSError, ValueError, PyPdfError) as error:
            sys.exit(f"Merge failed: {error}")
