import os

ENTRY = """Messy email list? One formula cleans, dedupes and sorts it (Google Sheets):

=SORT(UNIQUE(ARRAYFORMULA(LOWER(TRIM(FILTER(A2:A,A2:A<>""))))))

Example: column A in, result out
" Ana@Mail.com "  ->  ana@mail.com
ana@mail.com          budi@mail.com
" Budi@Mail.com"      citra@mail.com
(blank)
citra@mail.com
ANA@mail.com

Six messy rows become three clean addresses, A-Z. Paste new signups into column A; the list rebuilds itself.

When to use: merging signup/export lists where addresses return with different capitals or stray spaces.

Error checklist:
- #REF! means the result would overwrite cells below; clear that column first.
- Header sneaking in? Start at A2, not A1, or "email" joins the list.
- A cell of only spaces becomes one blank row; delete it in column A.
- Leading zeros: format column A as plain text before pasting, or 00123 becomes 123.
- Output is lowercase by design; never use where case matters, like passwords or IDs.
"""

assert "=SORT(UNIQUE(" in ENTRY
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
