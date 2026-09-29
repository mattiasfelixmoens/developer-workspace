# Installeer Python pakketten

```bash
uv pip install packaging
```

To install all required packages from a `requirements.txt` file (such as the one located at the top level of this GitHub repository) run the following command, assuming the file is in the same directory as your terminal session:

```bash
uv pip install -r requirements.txt
```


Alternatively, install the latest dependencies directly from the repository:

```bash
uv pip install -r https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/refs/heads/main/requirements.txt