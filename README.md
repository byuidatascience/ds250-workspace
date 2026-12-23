# DS 250 workspace

Your workspace for DS 250. One command installs Python, every package the course uses, and Quarto. Every project template is already in the `projects/` folder.

The same steps work on Windows, Mac and Linux.

## Set it up (once)

1. **Make your own copy.** At the top of this page, click **Use this template** → **Create a new repository**. Give it a name and create it.
2. **Clone your copy** to your computer, with GitHub Desktop (**File → Clone repository**) or VS Code (**Source Control → Clone Repository**).
3. **Open the folder in VS Code** (**File → Open Folder…**).
4. **Install uv**, the tool that installs everything else. In VS Code, open a terminal (**Terminal → New Terminal**) and paste the line for your computer:

   Mac or Linux:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Windows:

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Then close the terminal and open a new one.
5. **Install Python, the packages and Quarto:**

   ```bash
   uv sync
   ```

   The first time takes a few minutes. You don't need to install Python or Quarto any other way.

## Render a project

Each task's template is in `projects/`, grouped by unit (`projects/unit1/`, `projects/unit2/`, …). Open the one for your task, write your work in it, then render it:

```bash
uv run quarto render projects/unit1/unit1_task1_template.qmd
```

The `.html` file appears next to the `.qmd`. Upload that to Canvas.

To make a PDF instead (no LaTeX needed):

```bash
uv run quarto render projects/unit1/unit1_task1_template.qmd --to typst
```

Charts made with lets-plot show up in the HTML file but not yet in the PDF.

The Unit 3 baseball database (63 MB) downloads by itself the first time you render a Unit 3 project. If you want to run cells before your first render, get it first with `uv run python scripts/get_baseball_db.py`.

## If something goes wrong

- **`uv: command not found`**: close the terminal and open a new one, or restart VS Code.
- **A package seems missing**: run `uv sync` again.
- Still stuck? Post the full error message in the class Slack.

## Not supported yet

- **Windows on ARM** (for example, Snapdragon laptops): one course package, lets-plot, has no version for it yet.
