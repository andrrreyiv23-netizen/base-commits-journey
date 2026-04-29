.PHONY: help links check

help:
	@echo "make links   — проверка локальных ссылок в Markdown"
	@echo "make check   — все проверки сразу"

links:
	python3 scripts/check_links.py

check: links
	@echo "All checks passed."
