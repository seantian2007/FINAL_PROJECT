# Pixel Pet (E21 Final Project)

## 1. Download mpy-cross (once)

1. Open `boot_out.txt` on the CIRCUITPY drive. The first line says your version, e.g. `CircuitPython 9.2.1`.
2. Go to https://adafruit-circuit-python.s3.amazonaws.com/index.html?prefix=bin/mpy-cross/ → **macos** folder.
3. Download a file that starts with the **same first number** as your version (e.g. `mpy-cross-macos-universal-9.x.x`).
4. Rename it to `mpy-cross` and leave it in **Downloads**.

## 2. Compile (every time you change `YOUR_SCRIPT.py`)

In Terminal (change the last path to wherever you cloned this repo):

```bash
cd ~/Downloads
chmod +x mpy-cross
xattr -d com.apple.quarantine mpy-cross
./mpy-cross /path/to/FINAL_PROJECT/YOUR_SCRIPT.py
```

Lines 2 and 3 are only needed the first time. If line 3 says "No such xattr", that's fine.

## 3. Copy to the board

On CIRCUITPY you should have:

- `main.py`
- `YOUR_SCRIPT.mpy`
- ...

