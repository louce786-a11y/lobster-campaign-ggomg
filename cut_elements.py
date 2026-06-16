#!/usr/bin/env python3
"""
从 elements.png 抠 5 张 sprite 卡（去绿幕 + 精确定位）

小龙虾 demo 卡位（486×864 画布）：
- Card 1: x=  0- 72 (width 73)  → 9折 微辣尝鲜券（被裁切左边）
- Card 2: x= 78-169 (width 92)  → 7折 麻辣欢享券
- Card 3: x=175-296 (width 122) → 5折 半价龙虾王（CENTER, LARGEST）
- Card 4: x=304-393 (width 90)  → 6折 红魔狂欢券
- Card 5: x=399-484 (width 86)  → 8折 香辣派对券（被裁切右边）

y 范围：545-685
"""
import json
import numpy as np
from PIL import Image
from pathlib import Path

HERE = Path(__file__).parent
DEMO = HERE / "demo"
CARDS_DIR = DEMO / "cards"
CARDS_DIR.mkdir(exist_ok=True)

src = DEMO / "elements.png"
img = Image.open(src)
arr = np.array(img)
H, W = arr.shape[:2]
print(f"📐 elements.png: {W}×{H}")

# 绿幕判断
r, g, b = arr[:,:,0], arr[:,:,1], arr[:,:,2]
is_green = (g > 180) & (r < 100) & (b < 100) & (g > r + 60) & (g > b + 60)
print(f"🟢 绿幕像素: {is_green.sum()} / {H*W} ({is_green.mean()*100:.1f}%)")

# 先去绿幕保存 transparent 版本
alpha = np.where(is_green, 0, 255).astype(np.uint8)
arr_rgba = np.dstack([arr, alpha])
Image.fromarray(arr_rgba).save(DEMO / "elements-transparent.png", optimize=True)
print(f"✅ elements-transparent.png")

# 精确卡位边界（基于列密度谷值）
CARDS = [
    {"x1": 0,   "x2": 72,  "y1": 545, "y2": 685, "id": 1},  # 9折
    {"x1": 78,  "x2": 169, "y1": 545, "y2": 685, "id": 2},  # 7折
    {"x1": 175, "x2": 296, "y1": 540, "y2": 690, "id": 3},  # 5折 中央最大（更大）
    {"x1": 304, "x2": 393, "y1": 545, "y2": 685, "id": 4},  # 6折
    {"x1": 399, "x2": 484, "y1": 545, "y2": 685, "id": 5},  # 8折
]

cards = []
for c in CARDS:
    x1, x2, y1, y2 = c["x1"], c["x2"], c["y1"], c["y2"]
    sprite_arr = arr_rgba[y1:y2, x1:x2+1].copy()
    # 卡内也去绿幕
    sprite_arr[is_green[y1:y2, x1:x2+1], 3] = 0
    sprite = Image.fromarray(sprite_arr)
    sprite_path = CARDS_DIR / f"card-{c['id']}.png"
    sprite.save(sprite_path, optimize=True)
    cards.append({
        "id": f"card-{c['id']}",
        "x_range": [x1, x2],
        "y_range": [y1, y2],
        "size": list(sprite.size),
        "path": f"cards/card-{c['id']}.png",
    })
    print(f"  ✅ card-{c['id']}.png: {sprite.size} (x={x1}-{x2}, y={y1}-{y2})")

meta = {
    "source": "elements.png",
    "size": [W, H],
    "transparent_png": "elements-transparent.png",
    "cards": cards,
}
(DEMO / "element-bboxes.json").write_text(
    json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
)
print(f"\n✅ element-bboxes.json")