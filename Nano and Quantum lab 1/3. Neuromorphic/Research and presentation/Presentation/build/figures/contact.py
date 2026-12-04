"""Contact sheet of all data figures and photos: assets/_contact_data.png"""
import os
from PIL import Image, ImageDraw, ImageFont
from style import ASSETS, FONTS

NAMES = ["iv_loop_r5c5", "iv_loop_r5c5_wide", "iv_five_devices", "vset_vreset_loops", "rt_r5c5", "rt_r5c5_wide",
         "rt_arrhenius", "pulse_probe_test", "pulse_smd_resistance", "pulse_r5c5_no_switch", "relax_2p2_set",
         "relax_2p2_recovery", "relax_2p2_recovery_wide", "loadline_design",
         "photo_setup_labeled", "photo_chip_labeled", "photo_smd"]


def make(cell=(900, 560), cols=4):
    names = [n for n in NAMES if os.path.exists(os.path.join(ASSETS, n + ".png"))]
    rows = (len(names) + cols - 1) // cols
    W, H = cell
    sheet = Image.new("RGB", (cols * W, rows * (H + 50)), "white")
    d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.ttf"), 26)
    for k, n in enumerate(names):
        im = Image.open(os.path.join(ASSETS, n + ".png")).convert("RGB")
        im.thumbnail((W - 30, H - 10), Image.LANCZOS)
        x, y = (k % cols) * W, (k // cols) * (H + 50)
        sheet.paste(im, (x + (W - im.width) // 2, y + 45 + (H - 10 - im.height) // 2))
        d.text((x + 15, y + 8), n, fill=(19, 35, 58), font=font)
        d.rectangle([x + 2, y + 2, x + W - 3, y + H + 47], outline=(203, 210, 220), width=2)
    out = os.path.join(ASSETS, "_contact_data.png")
    sheet.save(out)
    print("  saved", out, sheet.size)
