#!/usr/bin/env python3
"""
Скрипт для генерации структуры проекта и содержимого файлов в context.txt.
Исключает директории __pycache__ и .venv, а также сам файл запуска read.py.
"""

import os
from pathlib import Path
from typing import List

# Конфигурация исключений
EXCLUDED_DIRS: set[str] = {"__pycache__", ".venv"}
SCRIPT_NAME: str = "read.py"
OUTPUT_FILE: str = "context.txt"


def generate_project_context() -> None:
    root_dir = Path.cwd()
    structure_lines: List[str] = []
    content_lines: List[str] = []

    def _scan_directory(current_dir: Path, indent: str = "") -> None:
        """Рекурсивно обходит директории, формирует структуру и читает файлы."""
        try:
            entries = sorted(current_dir.iterdir(), key=lambda p: p.name.lower())
        except PermissionError:
            return

        # Фильтрация директорий и файлов согласно требованиям
        sub_dirs = [p for p in entries if p.is_dir() and p.name not in EXCLUDED_DIRS]
        files = [p for p in entries if p.is_file() and p.name != SCRIPT_NAME]

        # Обработка поддиректорий
        for d in sub_dirs:
            structure_lines.append(f"{indent}{d.name}/")
            _scan_directory(d, indent + "  ")

        # Обработка файлов
        for f in files:
            structure_lines.append(f"{indent}{f.name}")
            rel_path = f.relative_to(root_dir)

            try:
                content = f.read_text(encoding="utf-8")
                content_lines.append(f"\n--- {rel_path} ---\n{content}")
            except UnicodeDecodeError:
                content_lines.append(f"\n--- {rel_path} ---\n[Binary or non-UTF-8 file omitted]")
            except Exception as e:
                content_lines.append(f"\n--- {rel_path} ---\n[Read error: {e}]")

    _scan_directory(root_dir)

    # Запись результата в файл
    with open(root_dir / OUTPUT_FILE, "w", encoding="utf-8") as output:
        output.write("=== PROJECT STRUCTURE ===\n")
        output.write("\n".join(structure_lines))
        output.write("\n\n=== FILE CONTENTS ===\n")
        output.write("".join(content_lines))

    print(f"Context successfully generated and saved to '{OUTPUT_FILE}'.")


if __name__ == "__main__":
    generate_project_context()