"""Day 82 · PDF merger solution

Append documents in the requested order. Read the result back to verify the page count.

Try it: Reverse the input list and compare the page widths.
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


output = BytesIO()
merge([sample(300), sample(500)], output)
pages = PdfReader(output).pages
assert len(pages) == 2
print([float(page.mediabox.width) for page in pages])
