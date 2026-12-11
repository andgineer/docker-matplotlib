from io import BytesIO
from pathlib import Path

import matplotlib
import numpy as np
from matplotlib import font_manager
from matplotlib import pyplot as plt


pins = (Path(__file__).resolve().parents[1] / "requirements.txt").read_text().splitlines()
for package in (matplotlib, np):
    installed = f"{package.__name__}=={package.__version__}"
    assert installed in pins, f"{installed} does not match requirements.txt"

plt.switch_backend("Agg")
x = np.linspace(0, 2 * np.pi, 100)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x))
title = ax.set_title("Sine wave", family="xkcd")
font = font_manager.findfont(title.get_fontproperties(), fallback_to_default=False)

png = BytesIO()
fig.savefig(png, format="png")
plt.close(fig)
png.seek(0)
pixels = plt.imread(png, format="png")
assert np.any(pixels != pixels[0, 0]), "Rendered PNG is blank"

print(
    f"Matplotlib {matplotlib.__version__}, NumPy {np.__version__}: "
    f"rendered {pixels.shape[1]}x{pixels.shape[0]} PNG with {Path(font).name}"
)
