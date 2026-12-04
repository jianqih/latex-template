.PHONY: all paper slides clean

PAPER_TARGETS := working-paper-template cv-template research-proposal-template cover-letter-template online-appendix-template
SLIDES_TARGETS := slides_template

all: paper slides

paper:
	cd paper && latexmk -pdf $(addsuffix .tex,$(PAPER_TARGETS))
	cd paper && latexmk -pdf -bibtex- report-template.tex

slides:
	cd slides && latexmk -pdf $(addsuffix .tex,$(SLIDES_TARGETS))

working-paper:
	cd paper && latexmk -pdf working-paper-template.tex

cv:
	cd paper && latexmk -pdf cv-template.tex

proposal:
	cd paper && latexmk -pdf research-proposal-template.tex

cover-letter:
	cd paper && latexmk -pdf cover-letter-template.tex

appendix:
	cd paper && latexmk -pdf online-appendix-template.tex

report:
	cd paper && latexmk -pdf -bibtex- report-template.tex

beamer:
	cd slides && latexmk -pdf slides_template.tex

clean:
	cd paper && latexmk -c
	cd slides && latexmk -c
