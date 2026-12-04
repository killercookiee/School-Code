#!/bin/zsh
# check_chapter.sh <ID> : builds Research/sections/<ID>_*.tex alone with the shared preamble and its own
# bibliography (Research/bib/<ID>.bib), and reports errors, undefined citations, missing figures and page count.
# The chapter is ready only when the last line says "CHAPTER OK".
export PATH="/Library/TeX/texbin:$PATH"
export max_print_line=2000 error_line=254 half_error_line=238   # no wrapped log lines, so the checks below see whole messages
ID="$1"
[ -z "$ID" ] && { echo "usage: check_chapter.sh <ID>"; exit 2; }
R="${0:A:h:h:h}/Research"
cd "$R" || exit 2
SEC=(sections/${ID}_*.tex(N))
[ ${#SEC} -eq 0 ] && { echo "no file sections/${ID}_*.tex"; exit 2; }
[ ${#SEC} -gt 1 ] && { echo "more than one file for $ID: $SEC (keep exactly one)"; exit 2; }
B="_build/$ID"; mkdir -p "$B"
BIBLINE=""
[ -f "bib/$ID.bib" ] && BIBLINE="\\bibliographystyle{unsrtnat}\\bibliography{bib/$ID}"
cat > "$B/test.tex" <<EOF
\\documentclass[11pt,a4paper]{report}
\\input{preamble}
\\begin{document}
\\input{${SEC[1]%.tex}}
$BIBLINE
\\end{document}
EOF
run() { pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$B" "$B/test.tex" > "$B/pdflatex.out" 2>&1; }
run; RC=$?
if [ $RC -ne 0 ]; then
  echo "LATEX ERROR (first one):"; grep -n -A6 -m1 '^!' "$B/test.log" | head -14
  grep -n '^l\.[0-9]' "$B/test.log" | head -3
  echo "CHAPTER FAILS"; exit 1
fi
if [ -n "$BIBLINE" ]; then
  ( BIBINPUTS="$R:" BSTINPUTS="$R:" bibtex "$B/test" > "$B/bibtex.out" 2>&1 )
  grep -E "^(Warning--|I couldn't|I found no|Repeated entry|.*---line)" "$B/bibtex.out" | head -12
  run; run
fi
BAD=0
U=$(grep -c "Citation .* undefined" "$B/test.log"); [ "$U" -gt 0 ] && { echo "UNDEFINED CITATIONS: $(grep -o "Citation \`[^']*'" "$B/test.log" | sort -u | tr '\n' ' ')"; BAD=1; }
REFS=$(grep -o "Reference \`[^']*'" "$B/test.log" | sort -u | grep -v "\`ch:" | tr '\n' ' ')   # \ref{ch:XX} to another chapter resolves only in the full build: not a problem here
[ -n "$REFS" ] && { echo "UNDEFINED REFERENCES: $REFS"; BAD=1; }
XR=$(grep -o "Reference \`ch:[^']*'" "$B/test.log" | sort -u | wc -l | tr -d ' '); [ "$XR" -gt 0 ] && print -r -- "note: $XR references to other chapters will resolve in the full build"
M=$(grep -c "File .* not found" "$B/test.log"); [ "$M" -gt 0 ] && { echo "MISSING FILES: $(grep -o "File \`[^']*' not found" "$B/test.log" | sort -u | tr '\n' ' ')"; BAD=1; }
O=$(grep -c "Overfull \\\\hbox" "$B/test.log"); BIG=$(grep -E "Overfull \\\\hbox \(([0-9]{2,})\." "$B/test.log" | grep -vE "\((1[0-9])\." | wc -l | tr -d ' ')
[ "$BIG" -gt 0 ] && echo "note: $BIG lines stick out of the margin by more than 20 pt (wide table, long URL or formula): fix them"
grep -q "Missing character" "$B/test.log" && { echo "MISSING CHARACTERS (a symbol typed directly that the font lacks): $(grep -m3 'Missing character' "$B/test.log")"; BAD=1; }
P=$(grep -o "Output written on .* (\([0-9]*\) page" "$B/test.log" | grep -o "[0-9]* page")
echo "pages: $P | pdf: $R/$B/test.pdf"
[ $BAD -eq 0 ] && echo "CHAPTER OK" || { echo "CHAPTER HAS PROBLEMS"; exit 1; }
