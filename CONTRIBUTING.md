# Contributing

You do not need to write code to help. Teachers, researchers and developers are all welcome.

## Ways to help

- **Use the kit on a tutor** and tell us what was unclear or missing.
- **Question a score.** If you think a table is wrong for some learners, open an issue with your reasons and, if you can, a source.
- **Take an open question** from the [README](README.md#contribute-open-questions-that-need-you).
- **Fix or improve** the code or the documentation.

Please open an issue before starting anything large, so that nobody works for nothing.

## Never include

- Personal data, or conversations with real students.
- Case narratives from arXiv:2610.12125. They were written with Grok, and xAI's terms do not allow using its output to train competing models.
- Material you do not have the right to publish.

## Change the code

```bash
git clone https://github.com/teachingsignal/teachingsignal
cd teachingsignal
pip install -e ".[dev]"
pytest
ruff check .
ruff format .
```

Three rules keep results comparable:

1. The values in `domains/tutoring/matrices.py` do not change within a version line. A proposal to change them is an issue first.
2. The core of the package never mentions tutors or students. Anything specific to tutoring goes in `domains/tutoring`.
3. The tests that reproduce the figures of the paper must pass.

A maintainer reviews every change before it is merged. By contributing you agree that your code is shared under the MIT License, and your data and documentation under CC BY 4.0.
