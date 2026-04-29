# Создание и клонирование репозитория

Два сценария: завести новый репо или клонировать существующий.

## Создать с нуля локально

```bash
mkdir my-project && cd my-project
git init -b main
echo "# my-project" > README.md
git add README.md
git commit -m "chore: initial commit"
```

После этого создай пустой репо на github.com через UI и привяжи:

```bash
git remote add origin https://github.com/andrrreyiv23-netizen/my-project.git
git push -u origin main
```

## Создать на GitHub и клонировать

1. github.com → New repository → имя, описание, **Public**.
2. Сразу галочки: «Add a README», «Add .gitignore» (по нужному шаблону), «MIT License» — чтобы был initial commit.
3. Локально:

```bash
git clone https://github.com/andrrreyiv23-netizen/my-project.git
cd my-project
```

## Клонировать чужой публичный репо

```bash
git clone https://github.com/Andrrreyiv/base-commits-journey.git
```

Без write-доступа — только pull. Чтобы предлагать изменения, нужно сделать fork → clone своего fork → push в свой fork → Pull Request.

## Проверка

```bash
git remote -v        # видим origin → https://github.com/...
git status           # On branch main, nothing to commit
git log --oneline    # хотя бы один коммит
```
