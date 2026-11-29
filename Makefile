.PHONY: cv faculty industry
CV_LATEX = latexmk -lualatex -halt-on-error -interaction=nonstopmode
cv_source = main.tex
cv_output = letter
faculty: cv_source = examples/faculty.tex
faculty: cv_output = faculty
industry: cv_source = examples/industry.tex
industry: cv_output = industry

cv faculty industry:
	@set -e; build=$$(mktemp -d .cv-build-XXXXXX); \
	trap 'rm -rf "$$build"' EXIT; \
	$(CV_LATEX) -jobname="$(cv_output)" -outdir="$$build/tagged" "$(cv_source)"; \
	$(CV_LATEX) -jobname="$(cv_output)" '-usepretex=\def\CVPrintLayout{}' -outdir="$$build/print" "$(cv_source)"; \
	uv run --script template/tag_layout.py "$$build/print/$(cv_output).pdf" \
	  "$$build/tagged/$(cv_output).pdf" "$$build/final.pdf"; \
	mv "$$build/final.pdf" "$(cv_output).pdf"
