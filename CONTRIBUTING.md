# Contributing

Thank you for improving this project.

## Workflow

1. Fork the repository and create a feature branch.
2. Keep changes focused and clearly scoped.
3. Update notebook narratives or documentation when behavior changes.
4. Run the notebook end-to-end (or run changed sections) before opening a PR.
5. Include a concise PR description with:
   - engineering rationale
   - data/assumption changes
   - output impact

## Suggested Checks Before PR

- `pip install -r requirements.txt`
- Open `Notebook1.ipynb` and verify cells run in order.
- If visuals change, regenerate outputs using:
  - `python scripts/extract_notebook_images.py Notebook1.ipynb --output images`

## Style Notes

- Keep production-engineering interpretation explicit.
- Prefer transparent assumptions over implicit defaults.
- Do not commit proprietary datasets to public repos.
