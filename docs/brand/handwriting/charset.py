# Peppermint Hand v1 template: 3 pages, 7 cols x 8 rows each
PAGES = [
  list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + list("0123456789") + list(".,:;!?'\"-()&@#$%/*+=_~"),
  list("abcdefghijklmnopqrstuvwxyz") + [None,None] + list("abcdefghijklmnopqrstuvwxyz") + ["→","↳","✓","✕","★","♡"],
]
# page 2 holds every lowercase letter twice: the second row of each becomes the ".alt" glyph
COLS, ROWS = 7, 9
LABEL={"→":"arrow","↳":"turn arrow","✓":"tick","✕":"cross","★":"star","♡":"heart","_":"under","~":"tilde"}
