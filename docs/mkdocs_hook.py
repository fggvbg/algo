"""Сохраняем пути из README без второй копии Markdown в репозитории."""

from pathlib import Path

from mkdocs.structure.files import File, Files


def on_files(files, config):
    root = Path(config.config_file_path).resolve().parent
    # Сохраняем ресурсы темы. Страницы и приложения берём относительно корня.
    result = Files(f for f in files if f.src_dir != config.docs_dir)
    for pattern in (
        "*.md", "*.py", "tests/*.py", "requirements-docs.txt", "mkdocs.yml",
        "docs/*.md", "docs/*.docx", "docs/api/*.html", "docs/build/html/**/*",
    ):
        for path in root.glob(pattern):
            if path.is_file() and not any(p.startswith(".") for p in path.relative_to(root).parts):
                uri = path.relative_to(root).as_posix()
                result.append(File.generated(config, uri, abs_src_path=str(path)))
    return result
