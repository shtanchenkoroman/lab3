"""Лабораторна №3: опукла оболонка множини точок (алгоритм Ендрю / monotone chain)."""
import sys
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 960, 540
BLUE = (0, 0, 255)


def read_points(path):
    pts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            p = line.split()
            if len(p) >= 2:
                pts.append((int(p[0]), int(p[1])))
    return pts


def cross(o, a, b):
    """Векторний добуток (a-o)x(b-o): >0 - лівий поворот."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    """Алгоритм Ендрю, O(n log n). Повертає вершини проти годинникової стрілки."""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def save_hull(hull, path):
    with open(path, "w", encoding="utf-8") as f:
        for x, y in hull:
            f.write(f"{x} {y}\n")


def to_img(p):
    """(0,0) внизу ліворуч, Y вгору."""
    return (p[0], HEIGHT - 1 - p[1])


def draw(points, hull, out_path, with_points):
    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    d = ImageDraw.Draw(img)
    if with_points:
        d.point([to_img(p) for p in points], fill=(0, 0, 0))
    poly = [to_img(p) for p in hull]
    d.line(poly + [poly[0]], fill=BLUE, width=1)
    img.save(out_path)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "DS8.txt"
    points = read_points(src)
    hull = convex_hull(points)
    save_hull(hull, "hull.txt")
    draw(points, hull, "hull_only.png", False)
    draw(points, hull, "hull_with_points.png", True)
    print(f"Точок: {len(points)}, вершин оболонки: {len(hull)}")
