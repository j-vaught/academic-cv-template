.PHONY: cv
cv:
	@set -e; build=$$(mktemp -d .cv-build-XXXXXX); \
	trap 'rm -rf "$$build"' EXIT; \
	latexmk -lualatex -halt-on-error -interaction=nonstopmode \
	  -outdir="$$build" -jobname=letter main.tex; \
	mv "$$build/letter.pdf" letter.pdf
