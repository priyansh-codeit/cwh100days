"""Day 76 · Exercise 8 · Merge PDFs

A PDF writer can assemble pages in order and save the result to a stream.

Try it: Combine pages from two separate documents instead of making blank pages.
"""

from io import BytesIO
from pypdf import PdfWriter

writer = PdfWriter()
writer.add_blank_page(width=300, height=400)
buffer = BytesIO()
writer.write(buffer)
print("PDF bytes:", len(buffer.getvalue()))
