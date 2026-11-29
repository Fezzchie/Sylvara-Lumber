# Sylvara Lumber

## Sylvara Auto Cutting

A Windows desktop macro for the wood-chopping timing minigame on the Sylvara Minecraft Java server. It detects the moving indicator and clicks at the target. This is an external application, not an in-game Minecraft mod.

## Showcase

![Sylvara Auto Cutting running during the Minecraft chopping minigame](assets/showcase.png)

## Download

Get the latest files from the [GitHub Releases page](https://github.com/bladenadahermawan7f24-netizen/Sylvara-Lumber/releases/latest):

- [SylvaraAutoCutting.exe](https://github.com/bladenadahermawan7f24-netizen/Sylvara-Lumber/releases/latest/download/SylvaraAutoCutting.exe)
- [lumber.json configuration](https://github.com/bladenadahermawan7f24-netizen/Sylvara-Lumber/releases/latest/download/lumber.json)

Run the executable, import `lumber.json` using **Import Settings**, and press **F1** to toggle the macro.

## Run from Source

```bash
git clone https://github.com/bladenadahermawan7f24-netizen/Sylvara-Lumber.git
cd Sylvara-Lumber
python -m pip install .
python main.py
```

Build the executable with `python scripts/build.py`.
