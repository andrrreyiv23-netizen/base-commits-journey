.PHONY: help links hygiene headings line-endings large-files repo-files progress-ids docs-index test check

help:
	@echo "make links        — проверка локальных ссылок в Markdown"
	@echo "make hygiene      — trailing whitespace, final newline, табы"
	@echo "make headings     — иерархия Markdown-заголовков"
	@echo "make line-endings — все текстовые файлы должны быть LF"
	@echo "make large-files  — лимит 1 MiB"
	@echo "make repo-files   — наличие ключевых файлов"
	@echo "make progress-ids — уникальность ID в PROGRESS.md"
	@echo "make docs-index   — все docs/*.md перечислены в индексе"
	@echo "make test         — юнит-тесты"
	@echo "make check        — все проверки + тесты"

links:
	python3 scripts/check_links.py

hygiene:
	python3 scripts/check_markdown_hygiene.py

headings:
	python3 scripts/check_headings.py

line-endings:
	python3 scripts/check_line_endings.py

large-files:
	python3 scripts/check_large_files.py

repo-files:
	python3 scripts/validate_repo.py

progress-ids:
	python3 scripts/validate_progress_ids.py

docs-index:
	python3 scripts/validate_docs_index.py

test:
	python3 -m unittest discover -s tests -v

check: links hygiene headings line-endings large-files repo-files progress-ids docs-index test
	@echo "All checks passed."
