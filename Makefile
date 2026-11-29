.PHONY: cv
CV_LATEX = latexmk -lualatex -halt-on-error -interaction=nonstopmode -jobname=letter

cv:
	@set -e; build=$$(mktemp -d .cv-build-XXXXXX); \
	trap 'rm -rf "$$build"' EXIT; \
	$(CV_LATEX) -outdir="$$build/tagged" main.tex; \
	$(CV_LATEX) '-usepretex=\def\CVPrintLayout{}' -outdir="$$build/print" main.tex; \
	uv run --script template/tag_layout.py "$$build/print/letter.pdf" \
	  "$$build/tagged/letter.pdf" "$$build/final.pdf"; \
	mv "$$build/final.pdf" letter.pdf
