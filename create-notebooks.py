
import json
from pathlib import Path

notebooks = {
    "01-unchanged": "Unchanged notebook",
    "02-teacher-update": "Teacher update",
    "03-student-work": "Student work",
    "04-conflict": "Teacher and student update",
}

for name, title in notebooks.items():
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "id": "introduction",
                "metadata": {},
                "source": [f"# {title}\n", "\n", "Version 1"],
            },
            {
                "cell_type": "code",
                "id": "calculation",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["x = 10\n", "print(x)"],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }

    Path(f"{name}.ipynb").write_text(
        json.dumps(notebook, indent=1) + "\n",
        encoding="utf-8",
    )

