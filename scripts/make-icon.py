"""Draws docs/x3gps-icon.png, the square icon for mod lists: a pin at the end of a route, in the x3 look."""
import os
from PIL import Image, ImageDraw

BLACK, BLUE, TEXT = (8, 10, 14), (0, 140, 255), (235, 240, 248)
S = 4  # drawn at four times the size, then scaled down
d = ImageDraw.Draw(page := Image.new('RGB', (512 * S, 512 * S), BLACK))
p = lambda *xy: [((x + 8) * S, (y - 13) * S) for x, y in zip(xy[::2], xy[1::2])]  # centred
d.polygon(p(96, 400, 229.4, 400, 304.7, 324.7, 327.3, 347.3, 242.6, 432, 96, 432), fill=TEXT)  # the route
d.rectangle(p(70, 390, 122, 442), fill=TEXT)  # where it starts
d.polygon(p(206, 96, 386, 96, 426, 136, 426, 226, 316, 366, 206, 226), fill=BLUE)  # the pin, one corner cut
d.rectangle(p(276, 146, 356, 226), fill=BLACK)
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'x3gps-icon.png')
page.resize((512, 512), Image.LANCZOS).save(out)
