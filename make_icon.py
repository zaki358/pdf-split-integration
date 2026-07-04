"""icon.png の外周の白をフラッドフィルで透明化し、正方形の .ico を生成する。

使い方:
    python make_icon.py

入力 : icon.png
出力 : icon_transparent.png（確認用の透明背景 PNG）, icon.ico（exe 埋め込み用）
"""
from collections import deque
from PIL import Image

SRC = "icon.png"
OUT_PNG = "icon_transparent.png"
OUT_ICO = "icon.ico"
THRESHOLD = 205  # これ以上明るい（全チャンネル）ピクセルを背景白・薄いグレー枠とみなす

im = Image.open(SRC).convert("RGBA")
w, h = im.size
px = im.load()


def is_white(x, y):
    r, g, b, a = px[x, y]
    return r >= THRESHOLD and g >= THRESHOLD and b >= THRESHOLD and a > 0


# --- 縁からのフラッドフィルで「外周に繋がった白」だけを透明化 ---
# （内側の PDF 白文字は囲まれているので残る）
visited = [[False] * h for _ in range(w)]
q = deque()
for x in range(w):
    for y in (0, h - 1):
        if is_white(x, y) and not visited[x][y]:
            visited[x][y] = True
            q.append((x, y))
for y in range(h):
    for x in (0, w - 1):
        if is_white(x, y) and not visited[x][y]:
            visited[x][y] = True
            q.append((x, y))

cleared = 0
while q:
    x, y = q.popleft()
    r, g, b, _ = px[x, y]
    px[x, y] = (r, g, b, 0)  # 透明化
    cleared += 1
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < w and 0 <= ny < h and not visited[nx][ny] and is_white(nx, ny):
            visited[nx][ny] = True
            q.append((nx, ny))

print(f"透明化したピクセル数: {cleared}")

# --- 残った不透明領域のバウンディングボックスにクロップ ---
bbox = im.getbbox()
im = im.crop(bbox)
cw, ch = im.size

# --- 正方形の透明キャンバスに中央配置 ---
side = max(cw, ch)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(im, ((side - cw) // 2, (side - ch) // 2), im)

canvas.save(OUT_PNG)

# --- マルチサイズ .ico を生成 ---
sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
canvas.save(OUT_ICO, format="ICO", sizes=sizes)
print(f"保存: {OUT_PNG}, {OUT_ICO} (square {side}px)")
