from PIL import Image
import random
import os

random.seed(42)

collages = [
    'collage1.jpg', 'collage2.jpg', 'collage3.jpg',
    'collage4.jpg', 'collage5.jpg', 'collage6.jpg'
]

sticker_idx = 10

for cfile in collages:
    path = f'D:/workBubby/2026-05-22-task-3/{cfile}'
    if not os.path.exists(path):
        print(f'MISSING: {path}')
        continue
    img = Image.open(path).convert('RGBA')
    w, h = img.size
    print(f'{cfile}: {w}x{h}')

    num_crops = random.randint(2, 4)
    for _ in range(num_crops):
        crop_w = random.randint(120, min(350, w - 20))
        crop_h = random.randint(120, min(350, h - 20))
        x = random.randint(0, w - crop_w)
        y = random.randint(0, h - crop_h)
        crop = img.crop((x, y, x + crop_w, y + crop_h))

        datas = crop.getdata()
        newData = []
        for item in datas:
            r, g, b, a = item
            if r > 245 and g > 245 and b > 245:
                newData.append((255, 255, 255, 0))
            else:
                newData.append(item)
        crop.putdata(newData)

        outpath = f'D:/workBubby/2026-05-22-task-3/sticker{sticker_idx}.png'
        crop.save(outpath)
        print(f'  Saved {outpath} ({crop_w}x{crop_h})')
        sticker_idx += 1

print(f'Done. Total stickers: {sticker_idx - 10}')
