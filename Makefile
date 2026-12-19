# Build PDF and EPUB versions of the guide, the Vancouver channel sheet
# and the Vancouver monitoring guide.
# Needs pandoc (3.x) and typst on the PATH. Run `make` or `make clean`.

DIST    := dist
BUILD   := build
VERSION ?= $(shell git describe --tags --always --dirty 2>/dev/null || echo dev)
DATE    := $(shell date +%Y-%m-%d)

GUIDE   := $(DIST)/quansheng-uv-k5-guide
SHEET   := $(DIST)/vancouver-channel-reference
MONITOR := $(DIST)/vancouver-monitoring
SOURCES := README.md $(wildcard [0-9][0-9]-*.md)

PANDOC  := pandoc --from=gfm+attributes --lua-filter=book/filters.lua --metadata=date:"$(DATE) ($(VERSION))"
PDF     := --pdf-engine=typst -V papersize=us-letter

.PHONY: all guide sheet monitor clean
all: guide sheet monitor
guide: $(GUIDE).pdf $(GUIDE).epub
sheet: $(SHEET).pdf $(SHEET).epub
monitor: $(MONITOR).pdf $(MONITOR).epub

$(BUILD)/book/.stamp: $(SOURCES) scripts/prepare.py book/filters.lua
	rm -rf $(BUILD)/book
	python3 scripts/prepare.py book $(BUILD)/book
	python3 scripts/check_links.py $(BUILD)/book/*.md
	touch $@

$(BUILD)/sheet.md: 11-frequency-reference.md scripts/prepare.py
	python3 scripts/prepare.py sheet $@
	python3 scripts/check_links.py $@

$(GUIDE).pdf: $(BUILD)/book/.stamp book/guide.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/guide.yaml --toc --toc-depth=2 $(PDF) \
	  -V fontsize=10pt -o $@ $(BUILD)/book/*.md

$(GUIDE).epub: $(BUILD)/book/.stamp book/guide.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/guide.yaml --toc --toc-depth=2 \
	  --split-level=1 -o $@ $(BUILD)/book/*.md

$(SHEET).pdf: $(BUILD)/sheet.md book/sheet.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/sheet.yaml --shift-heading-level-by=-1 $(PDF) \
	  -V fontsize=9pt -o $@ $<

$(SHEET).epub: $(BUILD)/sheet.md book/sheet.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/sheet.yaml --shift-heading-level-by=-1 \
	  --split-level=1 -o $@ $<

$(BUILD)/monitor.md: vancouver-monitoring.md scripts/prepare.py
	python3 scripts/prepare.py doc vancouver-monitoring.md $@
	python3 scripts/check_links.py $@

$(MONITOR).pdf: $(BUILD)/monitor.md book/monitor.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/monitor.yaml --shift-heading-level-by=-1 $(PDF) \
	  -V fontsize=9pt -o $@ $<

$(MONITOR).epub: $(BUILD)/monitor.md book/monitor.yaml | $(DIST)
	$(PANDOC) --metadata-file=book/monitor.yaml --shift-heading-level-by=-1 \
	  --split-level=1 -o $@ $<

$(DIST):
	mkdir -p $@

clean:
	rm -rf $(BUILD) $(DIST)
