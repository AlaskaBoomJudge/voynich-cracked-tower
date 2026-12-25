HOW TO ADD A CONTESTANT

1. Let the program learn from give/A1.learn.txt only (or A2, B1, B2).
2. Let it fill give/A1.layout.txt: every x is one word. Same sheets, pages, lines, word counts.
3. Save the result as texts/<name>.A1.txt. One file may hold many texts (40 is good).
4. python -W ignore -X utf8 -B battle/ring.py score battle/texts/<name>.A1.txt

FILE FORMAT (plain EVA letters, words separated by spaces or dots)
  # any remark
  @text 0            a new text begins
  @sheet A2          a new sheet
  @page f2r          a new page. Keep the page names of the layout: tests need front and back of a leaf
  P pchedy qokain    first line of a paragraph
  L daiin chol       any other line

A finished text without sheets and pages: one line per line, starting each with "L ".
Leave out @sheet and @page. It is cut into texts of the right length and judged on
five kinds only (class 2). Never mix the two classes in one ranking.

A1, A2 = style A (scribe 1, plant pages). B1, B2 = style B (scribe 3, star list).
A1 learns from odd sheets and is judged on even ones. A2 is the swap. Same for B.
Rules: PROTOCOL.md. Tests in use: tests.json.
