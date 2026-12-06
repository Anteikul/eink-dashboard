from datetime import datetime
from unittest.mock import patch

from PIL import Image, ImageDraw

from layout_editor import render_custom

# The old 107×13 to 99×12 nearest-neighbor resize skipped source column 46.
glyphs = Image.new('1', (107, 13))
draw = ImageDraw.Draw(glyphs)
draw.point((0, 0), fill=1)
draw.line((46, 2, 46, 11), fill=1)
draw.point((106, 12), fill=1)

widget = {
    'type': 'date', 'variant': 'short', 'x': 0, 'y': 0, 'w': 107, 'h': 13,
    'size': 14, 'font': 'regular', 'align': 'left',
    'placement': {'x': 130, 'y': 45, 'scaleX': 99 / 107, 'scaleY': 12 / 13},
}
now = datetime(2026, 12, 6)
size = (250, 122)
with patch('layout_editor._draw_text', return_value=glyphs) as draw_text:
    for theme, ink in [('light', 0), ('dark', 1)]:
        pixels = render_custom([widget], now, theme, 'cs', size=size)
        assert draw_text.call_args.args[2] == 'Ne 6. 12. 2026'
        assert [pixels[y * size[0] + 173] for y in range(47, 56)] == [ink] * 9
        assert pixels[51 * size[0] + 172] != ink
        assert pixels[51 * size[0] + 174] != ink
        assert pixels[45 * size[0] + 130] == pixels[56 * size[0] + 228] == ink

print('Reduced date layers preserve a thin stroke in both display themes.')
