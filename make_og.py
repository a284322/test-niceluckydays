# -*- coding: utf-8 -*-
"""assets/og-cover.png (1200x630) 생성 – 심리테스트 상자 대표 이미지."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
W, H = 1200, 630
BOLD = "/workspace/fonts/Pretendard-Bold.otf"
SEMI = "/workspace/fonts/Pretendard-SemiBold.otf"

img = Image.new("RGB", (W, H), "#4c1d95")
px = img.load()

# 대각선 그라데이션 (#4c1d95 -> #6d28d9 -> #db2777 -> #f97316)
stops = [(0.0, (76, 29, 149)), (0.45, (109, 40, 217)), (0.78, (219, 39, 119)), (1.0, (249, 115, 22))]
for y in range(H):
    for x in range(0, W, 1):
        t = (x / W * 0.62 + y / H * 0.38)
        for i in range(len(stops) - 1):
            a, ca = stops[i]
            b, cb = stops[i + 1]
            if a <= t <= b:
                k = (t - a) / (b - a)
                c = tuple(int(ca[j] + (cb[j] - ca[j]) * k) for j in range(3))
                px[x, y] = c
                break

d = ImageDraw.Draw(img, "RGBA")
d.ellipse([880, -170, 1360, 310], fill=(255, 255, 255, 30))
d.ellipse([-160, 420, 320, 900], fill=(255, 255, 255, 22))

# 알약
pill_font = ImageFont.truetype(SEMI, 30)
d.rounded_rectangle([72, 64, 392, 126], radius=31, fill=(255, 255, 255, 44))
d.text((100, 79), "무료 · 회원가입 없음", font=pill_font, fill=(255, 255, 255, 245))

title = ImageFont.truetype(BOLD, 104)
d.text((68, 158), "심리테스트 상자", font=title, fill=(255, 255, 255, 255))

sub = ImageFont.truetype(BOLD, 50)
d.text((72, 300), "3분이면 내 유형이 나옵니다", font=sub, fill=(255, 255, 255, 240))

items = "돈 · 연애 · 멘탈 · 성격 · 여행 · 2027 행운"
it = ImageFont.truetype(SEMI, 36)
d.text((74, 386), items, font=it, fill=(255, 255, 255, 220))

d.rounded_nrectangle = None
d.line([74, 462, 1126, 462], fill=(255, 255, 255, 90), width=2)

url = ImageFont.truetype(BOLD, 40)
d.text((74, 500), "test.niceluckydays.com", font=url, fill=(255, 255, 255, 250))

small = ImageFont.truetype(SEMI, 30)
d.text((74, 556), "결과 카드 이미지 저장 · 결과 링크 공유", font=small, fill=(255, 255, 255, 200))

img.save(os.path.join(OUT, "og-cover.png"), optimize=True)
print("wrote", os.path.join(OUT, "og-cover.png"), img.size)
