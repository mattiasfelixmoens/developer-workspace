# UV

[Github link](https://github.com/astral-sh/uv)
[Documentatie](https://docs.astral.sh/uv/)

## Installeren

**macOS en Linux**<br />
```
curl -LsSf https://astral.sh/uv/install.sh | sh 
```
<br />

**Windows**
```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
<br />
**pip**

```
pip install uv
```

## Werken met UV

**Maak een project aan**
```
uv init example
```

**Voeg Python modules toe**
```
uv add pandas
```