# Mini CI/CD demo

A tiny FastAPI app used to see a real CI/CD pipeline run end to end.

## Run it locally first

```bash
pip install -r requirements.txt
pip install pytest httpx uvicorn
pytest tests/ -v
uvicorn app.main:app --reload
```

Visit http://localhost:8000/health and http://localhost:8000/add?a=2&b=3

## See CI/CD actually run (the real point of this project)

1. Create a new empty repo on GitHub (no README, no .gitignore — just empty).
2. From this folder:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: mini CI/CD demo"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
3. Go to your repo on GitHub → click the **Actions** tab.
4. You'll see a workflow run start automatically, titled "CI".
5. Click into it — you'll see two jobs: `test` and `build`, running the exact steps in `.github/workflows/ci.yml`.

## Try breaking it on purpose (this is the useful part)

Open `tests/test_main.py` and change this line:
```python
assert response.json() == {"result": 5}
```
to:
```python
assert response.json() == {"result": 999}
```

Commit and push:
```bash
git add tests/test_main.py
git commit -m "Break a test on purpose"
git push
```

Go back to the Actions tab — watch the `test` job fail with a red X, and notice the `build` job never even runs (because of `needs: test` in the workflow). That's CI doing its job: stopping bad code before it goes further.

Revert the change, push again, and watch it go green.

## What's actually happening

- `push` to `main` → GitHub triggers `.github/workflows/ci.yml`
- `test` job: installs deps, lints with ruff, runs pytest
- `build` job: only runs if `test` passes (`needs: test`) — builds the Docker image and confirms the container actually starts and responds to `/health`

This is CI. Add a deployment step after `build` (e.g. push image to a registry, deploy to a server) and it becomes full CI/CD.
