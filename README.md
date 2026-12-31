# Color Contrast Checker · TintTuner

**Make every word readable.** Check a color pair and find a passing text shade while keeping the background fixed.

[Download ZIP](https://github.com/vbqu/color-contrast-checker/archive/refs/heads/main.zip) · [MIT](LICENSE) · Built by [vbqu](https://github.com/vbqu)

![TintTuner in a Chromium browser](preview.png)

## Quick start

Extract the ZIP and open **index.html** in a modern browser. All processing happens locally. The app has no external dependencies and makes no network requests. Reloading resets the workspace.

Enter two opaque sRGB hex colors or use the pickers. If normal text misses 4.5 to 1, apply the suggested shade. Download CSS custom properties for the visible pair.

Uses WCAG 2 relative luminance and unrounded thresholds. The displayed value is truncated to two decimal places. Suggestions search two RGB lines toward black and white. They are not a global perceptual optimum. Gradients, transparency and font size detection are outside scope.

## Optional Windows setup

Run **Install.cmd** from the extracted folder to install for the current user. Setup copies the page into `%LOCALAPPDATA%\Programs\TintTuner` and adds a Start menu launcher. To uninstall, delete that folder and `%APPDATA%\Microsoft\Windows\Start Menu\Programs\TintTuner.cmd`.

## Development

Edit **index.html** directly. To run the offline browser tests, use Python 3.10+ and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the preview or `CHROMIUM` to specify a local browser executable.
