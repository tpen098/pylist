# Pylist

Build a Python music player one issue at a time. Start with a single song
and grow the same application into a player that manages playlists and plays audio.

Use your copy's [project board](../../projects) to choose work and track
progress, and its curriculum view for lesson order. See [TODO.md](TODO.md)
for a list of every issue, and track progress across the eight
[milestones](../../milestones).

## Set up the project

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

On GitHub, choose **Use this template**, then **Create a new repository**
under your own account. Work in your copy, never in the original.
Clone your copy, replacing `<your-username>` with your GitHub username.

```sh
git clone https://github.com/<your-username>/pylist.git
cd pylist
```

Creating your copy starts the **Course setup** workflow, which copies every
course issue, label and milestone into your repository. Check the **Actions**
tab after a minute. If it didn't run, open **Course setup** there and choose
**Run workflow**. Running it again only adds what's missing.

Then open issue **00. Set up your board** and follow its steps. Closing it
starts the **Board setup** workflow, which copies the course board into your
account and adds every course issue to it.

In your copy, open **Settings**, then **Collaborators**, and add `tpen098`.
Pull requests then request review from `tpen098` through
[`CODEOWNERS`](.github/CODEOWNERS).

Add yourself to `authors` in [`pyproject.toml`](pyproject.toml) and commit
that change on its own.

From the repository root, install dependencies and start the player.

```sh
uv sync --locked
uv run pylist
```

The first command installs the locked dependencies in `.venv`. The project
uses Python 3.12 by default. The starter prints `Hello from pylist!`.

In VS Code, install the recommended Python and Ruff extensions and select
the interpreter in `.venv`. Run **Python: Configure Tests** from the Command
Palette, choose **pytest**, then select **tests**. These settings stay local.

Add tests in `tests/test_*.py` using functions named `test_*`. Run
`uv run --locked pytest --collect-only` to see which tests CI will find.

## Take an issue from Ready to Done

### 1. Choose an issue

The project owner moves issues from **Backlog** to **Ready**. Pick a ready
issue, check its prerequisites, assign yourself, and move it to **In Progress**.
Use the issue's checklist to track what you've completed.

### 2. Create a branch

Start each issue from an up-to-date `master`. For example, for
[#1, My First Song](../../issues/1), run

```sh
git switch master
git pull --ff-only
git switch -c feature/1-my-first-song
```

Use the issue number and a short description in the branch name. Keep each
branch focused on one issue.

### 3. Write and check your code

Application code lives in [`src/pylist/`](src/pylist/) and tests live in
[`tests/`](tests/). For the first issue, edit `main()` in
[`src/pylist/main.py`](src/pylist/main.py). The command `uv run pylist`
calls this function through the entry point in [`pyproject.toml`](pyproject.toml).

Run the application to check your changes, then run the same checks as CI.

```sh
uv run pylist
uv sync --locked
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked mypy src tests
uv run --locked pytest
uv build
```

Use `uv run ruff check --fix` to apply safe lint fixes and `uv run ruff format`
to format the code. Review the changes before committing. If you add a
dependency with `uv add`, commit both `pyproject.toml` and `uv.lock`.

### 4. Commit and push

Review your changes and stage only the files that belong to the issue.
For issue #1, that might look like this.

```sh
git status
git diff
git add src/pylist/main.py
git diff --staged
git commit -m "Display song details from a dictionary"
git push -u origin HEAD
```

### 5. Open a pull request

Open a pull request against `master` and move the issue to **In Review**.
Describe what changed, how you tested it, and what the reviewer should see.
Include `Closes #1` in the description, replacing `1` with your issue number.

GitHub runs [Python checks](.github/workflows/ci.yml) and requests review
from [@tpen098](.github/CODEOWNERS). Push revisions to the same branch.
Keep it up to date with `master`, resolve review conversations, and get
approval on the latest changes before merging.

Merging the pull request closes the linked issue and moves it to **Done**.
Choose your next issue from **Ready** and start a fresh branch.

## License

[MIT](LICENSE.md)
