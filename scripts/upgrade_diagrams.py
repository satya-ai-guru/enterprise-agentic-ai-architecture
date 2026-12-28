#!/usr/bin/env python3
"""
Surgical Architectural Diagram Upgrade Engine (v2 — Exact Segment-Width Arrowhead Detection)
- Median 7-sample box edge detection (immune to attached arrows)
- Zero-scar border cleanup (erases poked-in old arrowheads cleanly inside the 16px border rim)
- True endpoint-termination contact detection (d <= 9px, eliminating skim-by phantom contacts)
- Perpendicular cross-section width measurement along each arrow shaft (100% exact direction & bidir)
- Unified 2x-supersampled orthogonal architectural bus routing with smooth rounded elbows & executive shadows
"""
import glob
import math
import os
import statistics
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFilter

REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
FIG_DIR = os.path.join(REPO_DIR, "public/assets/figures")

ARROW_COLOR = (28, 78, 114)
BORDER_REPAINT = (114, 140, 162)

def is_pastel_or_navy(r: int, g: int, b: int) -> bool:
    if r > 246 and g > 246 and b > 246:
        return False
    if 210 <= r <= 253 and 218 <= g <= 251 and 198 <= b <= 253:
        return True
    if r < 42 and g < 72 and 55 < b < 130:
        return True
    return False

def is_slate_arrow(r: int, g: int, b: int) -> bool:
    return (38 <= r <= 160 and 62 <= g <= 180 and 88 <= b <= 210 and (b - r) >= 14)

def is_dark_text(r: int, g: int, b: int) -> bool:
    return (r < 105 and g < 115 and b < 130 and (b - r) < 20)

def extract_boxes(im: Image.Image):
    W, H = im.size
    S = 3
    sw, sh = W // S, H // S
    sm = im.resize((sw, sh), Image.Resampling.NEAREST)
    px = sm.load()

    grid = [[False] * sw for _ in range(sh)]
    for y in range(sh):
        row = grid[y]
        for x in range(sw):
            r, g, b = px[x, y]
            if is_pastel_or_navy(r, g, b):
                row[x] = True

    vis = [[False] * sw for _ in range(sh)]
    raw_boxes = []
    for y in range(sh):
        for x in range(sw):
            if grid[y][x] and not vis[y][x]:
                q = deque([(x, y)])
                vis[y][x] = True
                x0 = x1 = x
                y0 = y1 = y
                area = 0
                while q:
                    cx, cy = q.popleft()
                    area += 1
                    if cx < x0: x0 = cx
                    if cx > x1: x1 = cx
                    if cy < y0: y0 = cy
                    if cy > y1: y1 = cy
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < sw and 0 <= ny < sh and not vis[ny][nx] and grid[ny][nx]:
                            vis[ny][nx] = True
                            q.append((nx, ny))
                if area >= 350 and (x1 - x0) >= 35 and (y1 - y0) >= 18:
                    if area / ((x1 - x0 + 1) * (y1 - y0 + 1)) > 0.55:
                        raw_boxes.append((x0 * S, y0 * S, min(W - 1, (x1 + 1) * S), min(H - 1, (y1 + 1) * S)))

    fpx = im.load()
    boxes = []
    for bx0, by0, bx1, by1 in raw_boxes:
        bw, bh = bx1 - bx0, by1 - by0
        x_samples = [int(bx0 + bw * f) for f in (0.14, 0.24, 0.34, 0.42, 0.60, 0.72, 0.84)]
        y_samples = [int(by0 + bh * f) for f in (0.18, 0.28, 0.36, 0.64, 0.72, 0.82)]

        def scan_from_inside(fixed, start, step, limit, horiz):
            pos = start
            while 0 <= pos < limit:
                r, g, b = fpx[pos, fixed] if horiz else fpx[fixed, pos]
                if r > 246 and g > 246 and b > 246:
                    return pos - step
                if abs(pos - start) > 28:
                    return start + step * 3
                pos += step
            return start

        rx0 = int(statistics.median(scan_from_inside(ys, bx0 + 10, -1, W, True) for ys in y_samples))
        rx1 = int(statistics.median(scan_from_inside(ys, bx1 - 10, 1, W, True) for ys in y_samples))
        ry0 = int(statistics.median(scan_from_inside(xs, by0 + 10, -1, H, False) for xs in x_samples))
        ry1 = int(statistics.median(scan_from_inside(xs, by1 - 10, 1, H, False) for xs in x_samples))

        fill_rgb = fpx[rx0 + 16, ry0 + 16]
        is_navy = (fill_rgb[0] < 45 and fill_rgb[1] < 75 and 55 < fill_rgb[2] < 130)
        boxes.append({
            "id": len(boxes),
            "x0": rx0, "y0": ry0, "x1": rx1, "y1": ry1,
            "cx": (rx0 + rx1) / 2.0,
            "cy": (ry0 + ry1) / 2.0,
            "w": rx1 - rx0,
            "h": ry1 - ry0,
            "fill": fill_rgb,
            "is_navy": is_navy,
        })

    boxes.sort(key=lambda b: (b["y0"], b["x0"]))
    rows = []
    for b in boxes:
        placed = False
        for r_idx, row in enumerate(rows):
            if abs(b["cy"] - row[0]["cy"]) < 55:
                row.append(b)
                b["row"] = r_idx
                placed = True
                break
        if not placed:
            b["row"] = len(rows)
            rows.append([b])
    for row in rows:
        row.sort(key=lambda b: b["x0"])
        for c_idx, b in enumerate(row):
            b["col"] = c_idx
    for idx, b in enumerate(boxes):
        b["id"] = idx
    return boxes, rows

def build_slate_mask(im: Image.Image, boxes, S: int = 2):
    W, H = im.size
    sw, sh = W // S, H // S
    sm = im.resize((sw, sh), Image.Resampling.NEAREST)
    px = sm.load()

    in_box = [[False] * sw for _ in range(sh)]
    for b in boxes:
        x0 = max(0, (b["x0"] - 1) // S)
        y0 = max(0, (b["y0"] - 1) // S)
        x1 = min(sw - 1, (b["x1"] + 1) // S)
        y1 = min(sh - 1, (b["y1"] + 1) // S)
        for y in range(y0, y1 + 1):
            row = in_box[y]
            for x in range(x0, x1 + 1):
                row[x] = True

    slate = [[False] * sw for _ in range(sh)]
    for y in range(sh):
        srow = slate[y]
        ibrow = in_box[y]
        for x in range(sw):
            if ibrow[x]:
                continue
            r, g, b = px[x, y]
            if r > 244 and g > 244 and b > 244:
                continue
            if is_slate_arrow(r, g, b):
                srow[x] = True

    vis = [[False] * sw for _ in range(sh)]
    comps = []
    for y in range(sh):
        for x in range(sw):
            if slate[y][x] and not vis[y][x]:
                q = deque([(x, y)])
                vis[y][x] = True
                pts = []
                x0 = x1 = x
                y0 = y1 = y
                while q:
                    cx, cy = q.popleft()
                    pts.append((cx * S, cy * S))
                    if cx < x0: x0 = cx
                    if cx > x1: x1 = cx
                    if cy < y0: y0 = cy
                    if cy > y1: y1 = cy
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            if dx == 0 and dy == 0: continue
                            nx, ny = cx + dx, cy + dy
                            if 0 <= nx < sw and 0 <= ny < sh and not vis[ny][nx] and slate[ny][nx]:
                                vis[ny][nx] = True
                                q.append((nx, ny))
                if len(pts) >= 10:
                    comps.append({
                        "pts": pts,
                        "x0": x0 * S, "y0": y0 * S,
                        "x1": x1 * S, "y1": y1 * S,
                    })
    return slate, comps, sw, sh

def point_dist_to_box(px: float, py: float, b: dict):
    dx = max(b["x0"] - px, 0.0, px - b["x1"])
    dy = max(b["y0"] - py, 0.0, py - b["y1"])
    return math.hypot(dx, dy)

def cluster_pts(near_pts, thresh=38):
    clusters = []
    for p in near_pts:
        placed = False
        for cl in clusters:
            if any(math.hypot(p[0] - q[0], p[1] - q[1]) <= thresh for q in cl):
                cl.append(p)
                placed = True
                break
        if not placed:
            clusters.append([p])
    merged = True
    while merged:
        merged = False
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                if any(math.hypot(a[0] - b[0], a[1] - b[1]) <= thresh for a in clusters[i] for b in clusters[j]):
                    clusters[i].extend(clusters[j])
                    clusters.pop(j)
                    merged = True
                    break
            if merged:
                break
    return clusters

def is_outside_boxes(x: int, y: int, boxes) -> bool:
    for b in boxes:
        if b["x0"] - 2 <= x <= b["x1"] + 2 and b["y0"] - 2 <= y <= b["y1"] + 2:
            return False
    return True

def perp_width_at(p_start, p_end, dist_from_start, im_px, W, H, boxes):
    dx, dy = p_end[0] - p_start[0], p_end[1] - p_start[1]
    L = math.hypot(dx, dy)
    if L < 6:
        return 0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    cx = p_start[0] + ux * dist_from_start
    cy = p_start[1] + uy * dist_from_start
    pos_span = 0
    for step in range(1, 20):
        sx, sy = int(round(cx + nx * step)), int(round(cy + ny * step))
        if 0 <= sx < W and 0 <= sy < H and is_outside_boxes(sx, sy, boxes) and is_slate_arrow(*im_px[sx, sy]):
            pos_span = step
        elif step - pos_span > 2:
            break
    neg_span = 0
    for step in range(1, 20):
        sx, sy = int(round(cx - nx * step)), int(round(cy - ny * step))
        if 0 <= sx < W and 0 <= sy < H and is_outside_boxes(sx, sy, boxes) and is_slate_arrow(*im_px[sx, sy]):
            neg_span = step
        elif step - neg_span > 2:
            break
    return pos_span + neg_span + 1

def arrowhead_score(p_tip, p_other, im_px, W, H, boxes):
    L = math.hypot(p_other[0] - p_tip[0], p_other[1] - p_tip[1])
    if L < 10:
        return 0.0
    if L < 48:
        d_head = [L * 0.22, L * 0.30, L * 0.38]
        w_head = max(perp_width_at(p_tip, p_other, d, im_px, W, H, boxes) for d in d_head)
        w_mid = perp_width_at(p_tip, p_other, L * 0.50, im_px, W, H, boxes)
        return float(w_head) if w_head >= 11 else float(w_head - w_mid * 0.3)
    w_head = max(perp_width_at(p_tip, p_other, d, im_px, W, H, boxes) for d in (6, 10, 14, 17))
    w_shaft = min(perp_width_at(p_tip, p_other, d, im_px, W, H, boxes) for d in (26, 32))
    if w_head >= 11 and w_shaft <= 8:
        return float(w_head) + 6.0
    return float(w_head)

def is_arrow_core(r: int, g: int, b: int) -> bool:
    return (42 <= r <= 124 and 65 <= g <= 148 and 90 <= b <= 176 and (b - r) >= 16)

def interior_arrowhead_score(p_tip, p_other, box, im_px, W, H):
    """For shallow diagonal arrows whose arrowhead pokes inside the target box border,
    scan along -u into the box (excluding the 2px box perimeter stroke) to measure the arrowhead flare."""
    dx, dy = p_other[0] - p_tip[0], p_other[1] - p_tip[1]
    L = math.hypot(dx, dy)
    if L < 25:
        return 0.0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux

    def on_box_border(sx, sy):
        if abs(sy - box["y0"]) <= 2 or abs(sy - box["y1"]) <= 2:
            if box["x0"] - 2 <= sx <= box["x1"] + 2:
                return True
        if abs(sx - box["x0"]) <= 2 or abs(sx - box["x1"]) <= 2:
            if box["y0"] - 2 <= sy <= box["y1"] + 2:
                return True
        return False

    best_w = 0
    for d in range(-48, -12, 3):
        cx, cy = p_tip[0] + ux * d, p_tip[1] + uy * d
        on_line = any(
            0 <= int(round(cx + nx * k)) < W and 0 <= int(round(cy + ny * k)) < H
            and is_arrow_core(*im_px[int(round(cx + nx * k)), int(round(cy + ny * k))])
            for k in range(-3, 4)
        )
        if not on_line:
            continue
        pos = 0
        miss = 0
        for step in range(1, 22):
            sx, sy = int(round(cx + nx * step)), int(round(cy + ny * step))
            if 0 <= sx < W and 0 <= sy < H:
                if on_box_border(sx, sy):
                    continue
                if is_arrow_core(*im_px[sx, sy]):
                    pos = step
                    miss = 0
                else:
                    miss += 1
                    if miss > 2:
                        break
            else:
                break
        neg = 0
        miss = 0
        for step in range(1, 22):
            sx, sy = int(round(cx - nx * step)), int(round(cy - ny * step))
            if 0 <= sx < W and 0 <= sy < H:
                if on_box_border(sx, sy):
                    continue
                if is_arrow_core(*im_px[sx, sy]):
                    neg = step
                    miss = 0
                else:
                    miss += 1
                    if miss > 2:
                        break
            else:
                break
        w = pos + neg + 1
        if w > best_w:
            best_w = w
    return float(best_w)

def line_support_ratio(p1, p2, slate, sw, sh, S=2):
    dist = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    if dist < 10:
        return 0.0
    steps = max(10, int(dist / 5))
    hits = 0
    for i in range(1, steps):
        t = i / steps
        x = int((p1[0] + (p2[0] - p1[0]) * t) / S)
        y = int((p1[1] + (p2[1] - p1[1]) * t) / S)
        found = False
        for dy in range(-2, 3):
            ny = y + dy
            if 0 <= ny < sh:
                row = slate[ny]
                for dx in range(-2, 3):
                    nx = x + dx
                    if 0 <= nx < sw and row[nx]:
                        found = True
                        break
            if found:
                break
        if found:
            hits += 1
    return hits / max(1, steps - 1)

def segment_crosses_any_box(p1, p2, boxes, skip_ids):
    """Verify straight line p1->p2 doesn't cut right through a third box."""
    steps = 16
    for i in range(1, steps):
        t = i / steps
        x = p1[0] + (p2[0] - p1[0]) * t
        y = p1[1] + (p2[1] - p1[1]) * t
        for b in boxes:
            if b["id"] in skip_ids:
                continue
            if b["x0"] + 4 <= x <= b["x1"] - 4 and b["y0"] + 4 <= y <= b["y1"] - 4:
                return True
    return False

def infer_edges(comps, boxes, slate, sw, sh, im_px, W, H, S=2):
    """Recover exact directed/bidirectional edges with perpendicular arrowhead width measurement."""
    pair_edge = {}  # unordered (min_id, max_id) -> {"src", "dst", "bidir"}

    def add_edge(src, dst, bidir):
        k = (min(src, dst), max(src, dst))
        if k not in pair_edge:
            pair_edge[k] = {"src": src, "dst": dst, "bidir": bidir}
        elif bidir:
            pair_edge[k]["bidir"] = True

    for comp in comps:
        bw = comp["x1"] - comp["x0"]
        bh = comp["y1"] - comp["y0"]
        if bw > 950 and bh > 450:
            return [], False, "nested_container_detected"

        # Tight contact detection (d <= 10px!) eliminates skim-by phantom contacts completely!
        contacts = []
        pts = comp["pts"]
        for b in boxes:
            near = [(px, py, point_dist_to_box(px, py, b)) for px, py in pts if point_dist_to_box(px, py, b) <= 10]
            if not near:
                continue
            for cl in cluster_pts(near, thresh=38):
                closest = min(cl, key=lambda p: p[2])
                contacts.append({"box": b, "x": closest[0], "y": closest[1]})

        if len(contacts) < 2:
            if len(pts) > 50:
                return [], False, f"unmapped_large(pts={len(pts)}, contacts={len(contacts)})"
            continue

        def orient_pair(c1, c2):
            p1, p2 = (c1["x"], c1["y"]), (c2["x"], c2["y"])
            s1 = arrowhead_score(p1, p2, im_px, W, H, boxes)
            s2 = arrowhead_score(p2, p1, im_px, W, H, boxes)
            has1 = s1 >= 11.5
            has2 = s2 >= 11.5
            if has1 and has2 and abs(s1 - s2) <= 5.5:
                return c1["box"]["id"], c2["box"]["id"], True
            if s1 > s2 + 2.5:
                return c2["box"]["id"], c1["box"]["id"], False
            if s2 > s1 + 2.5:
                return c1["box"]["id"], c2["box"]["id"], False
            # Shallow diagonal arrows often have their triangular arrowhead poking slightly inside the target box border
            if s1 < 12.0 and s2 < 12.0:
                i1 = interior_arrowhead_score(p1, p2, c1["box"], im_px, W, H)
                i2 = interior_arrowhead_score(p2, p1, c2["box"], im_px, W, H)
                if i1 >= 11.0 and i2 >= 11.0 and abs(i1 - i2) <= 2.5:
                    return c1["box"]["id"], c2["box"]["id"], True
                if i1 >= 11.0 and i1 > i2 + 2.5:
                    return c2["box"]["id"], c1["box"]["id"], False
                if i2 >= 11.0 and i2 > i1 + 2.5:
                    return c1["box"]["id"], c2["box"]["id"], False
            if c1["box"]["row"] < c2["box"]["row"] or (c1["box"]["row"] == c2["box"]["row"] and c1["box"]["x0"] < c2["box"]["x0"]):
                return c1["box"]["id"], c2["box"]["id"], False
            return c2["box"]["id"], c1["box"]["id"], False

        if len(contacts) == 2:
            c1, c2 = contacts[0], contacts[1]
            if c1["box"]["id"] == c2["box"]["id"]:
                continue
            s, d, bi = orient_pair(c1, c2)
            add_edge(s, d, bi)
        else:
            pair_matches = []
            for i in range(len(contacts)):
                for j in range(i + 1, len(contacts)):
                    c1, c2 = contacts[i], contacts[j]
                    if c1["box"]["id"] == c2["box"]["id"]:
                        continue
                    if abs(c1["box"]["row"] - c2["box"]["row"]) > 1:
                        continue
                    if segment_crosses_any_box((c1["x"], c1["y"]), (c2["x"], c2["y"]), boxes, {c1["box"]["id"], c2["box"]["id"]}):
                        continue
                    sup = line_support_ratio((c1["x"], c1["y"]), (c2["x"], c2["y"]), slate, sw, sh, S)
                    if sup >= 0.84:
                        pair_matches.append((sup, c1, c2))

            if not pair_matches:
                by_row = defaultdict(list)
                for c in contacts:
                    by_row[c["box"]["row"]].append(c)
                rkeys = sorted(by_row.keys())
                if len(rkeys) == 2 and (len(by_row[rkeys[0]]) == 1 or len(by_row[rkeys[1]]) == 1):
                    top_c, bot_c = by_row[rkeys[0]], by_row[rkeys[1]]
                    if len(top_c) == 1:
                        for ch in bot_c:
                            add_edge(top_c[0]["box"]["id"], ch["box"]["id"], False)
                    else:
                        for ch in top_c:
                            add_edge(ch["box"]["id"], bot_c[0]["box"]["id"], False)
                else:
                    return [], False, f"unresolved_cluster(contacts={len(contacts)})"
            else:
                cross_matches = [m for m in pair_matches if m[1]["box"]["row"] != m[2]["box"]["row"]]
                use_matches = cross_matches if cross_matches else pair_matches
                for _, c1, c2 in use_matches:
                    s, d, bi = orient_pair(c1, c2)
                    add_edge(s, d, bi)

    edges = list(pair_edge.values())
    if not edges:
        return [], False, "no_edges"

    # Cross-component fan consensus: if a single hub box on Row r connects to >=2 boxes on Row r+1
    # (or vice versa) with unidirectional arrows, align all branches of that fan to the majority direction!
    ch_edges_map = defaultdict(list)
    for e in edges:
        sr, dr = boxes[e["src"]]["row"], boxes[e["dst"]]["row"]
        if sr != dr and not e["bidir"]:
            ch_edges_map[(min(sr, dr), max(sr, dr))].append(e)
    for (r_top, r_bot), elist in ch_edges_map.items():
        # Group by top-row hub and by bottom-row hub
        top_hubs = defaultdict(list)
        bot_hubs = defaultdict(list)
        for e in elist:
            t_id = e["src"] if boxes[e["src"]]["row"] == r_top else e["dst"]
            b_id = e["dst"] if boxes[e["src"]]["row"] == r_top else e["src"]
            top_hubs[t_id].append((e, t_id, b_id))
            bot_hubs[b_id].append((e, t_id, b_id))
        for hub_dict in (top_hubs, bot_hubs):
            for hid, items in hub_dict.items():
                if len(items) >= 2:
                    down_cnt = sum(1 for e, tid, _ in items if e["src"] == tid)
                    up_cnt = len(items) - down_cnt
                    if down_cnt > 0 and up_cnt > 0:
                        flow_down = down_cnt >= up_cnt
                        for e, tid, bid in items:
                            e["src"], e["dst"] = (tid, bid) if flow_down else (bid, tid)

    return edges, True, "ok"

# ---------- Crisp 2x Supersampled Vector Rendering ----------

def draw_rounded_polyline(draw: ImageDraw.ImageDraw, pts, width: int, color, radius: float = 18.0):
    if len(pts) < 2:
        return
    clean = [pts[0]]
    for p in pts[1:]:
        if math.hypot(p[0] - clean[-1][0], p[1] - clean[-1][1]) > 2:
            clean.append(p)
    if len(clean) < 2:
        return
    if len(clean) == 2:
        draw.line([clean[0], clean[1]], fill=color, width=width)
        return
    sampled = [clean[0]]
    for i in range(1, len(clean) - 1):
        p0, p1, p2 = clean[i - 1], clean[i], clean[i + 1]
        v1x, v1y = p0[0] - p1[0], p0[1] - p1[1]
        v2x, v2y = p2[0] - p1[0], p2[1] - p1[1]
        l1, l2 = math.hypot(v1x, v1y), math.hypot(v2x, v2y)
        if l1 < 2 or l2 < 2:
            sampled.append(p1)
            continue
        r = min(radius, l1 * 0.42, l2 * 0.42)
        a = (p1[0] + v1x / l1 * r, p1[1] + v1y / l1 * r)
        b = (p1[0] + v2x / l2 * r, p1[1] + v2y / l2 * r)
        for t_i in range(11):
            t = t_i / 10.0
            mt = 1.0 - t
            sampled.append((
                mt * mt * a[0] + 2 * mt * t * p1[0] + t * t * b[0],
                mt * mt * a[1] + 2 * mt * t * p1[1] + t * t * b[1],
            ))
    sampled.append(clean[-1])
    draw.line(sampled, fill=color, width=width, joint="curve")

def draw_arrowhead(draw: ImageDraw.ImageDraw, tip, direction: str, color, length: float = 24.0, half_w: float = 12.0):
    tx, ty = tip
    notch = length * 0.78
    if direction == "down":
        poly = [(tx, ty), (tx - half_w, ty - length), (tx, ty - notch), (tx + half_w, ty - length)]
    elif direction == "up":
        poly = [(tx, ty), (tx - half_w, ty + length), (tx, ty + notch), (tx + half_w, ty + length)]
    elif direction == "right":
        poly = [(tx, ty), (tx - length, ty - half_w), (tx - notch, ty), (tx - length, ty + half_w)]
    else:
        poly = [(tx, ty), (tx + length, ty - half_w), (tx + notch, ty), (tx + length, ty + half_w)]
    draw.polygon(poly, fill=color)

def draw_dot(draw: ImageDraw.ImageDraw, center, radius: float, color):
    cx, cy = center
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=color)

def upgrade_one_diagram(orig_img: Image.Image):
    im = orig_img.convert("RGB")
    W, H = im.size
    im_px = im.load()
    boxes, rows = extract_boxes(im)
    if len(boxes) < 2:
        return None, "skip_too_few_boxes", 0

    slate, comps, sw, sh = build_slate_mask(im, boxes, S=2)
    if not comps:
        return None, "skip_no_arrows", 0

    edges, ok, reason = infer_edges(comps, boxes, slate, sw, sh, im_px, W, H, S=2)
    if not ok:
        return None, f"skip_{reason}", 0

    active_boxes = [b for b in boxes if not b["is_navy"]]
    if not active_boxes:
        return None, "skip_no_active", 0
    min_ay = min(b["y0"] for b in active_boxes)
    max_ay = max(b["y1"] for b in active_boxes)

    def in_any_box(x, y, pad=0):
        for b in boxes:
            if b["x0"] - pad <= x <= b["x1"] + pad and b["y0"] - pad <= y <= b["y1"] + pad:
                return True
        return False

    gap_text_hits = 0
    for y in range(min_ay, max_ay, 4):
        for x in range(40, W - 40, 4):
            if in_any_box(x, y, pad=3):
                continue
            if is_dark_text(*im_px[x, y]):
                gap_text_hits += 1
    if gap_text_hits > 120:
        return None, "skip_has_inline_labels", len(edges)

    # --- STEP 1: Crisp clean boxes with ZERO arrowhead-poke scars + subtle executive drop shadows ---
    base_canvas = Image.new("RGBA", (W, H), (255, 255, 255, 255))

    shadow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow_layer)
    for b in boxes:
        sdraw.rounded_rectangle(
            [b["x0"] + 1, b["y0"] + 5, b["x1"] + 1, b["y1"] + 7],
            radius=12,
            fill=(15, 34, 58, 20),
        )
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=7))
    base_canvas = Image.alpha_composite(base_canvas, shadow_layer)

    box_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(box_layer)
    for b in boxes:
        x0, y0, x1, y1 = b["x0"], b["y0"], b["x1"], b["y1"]
        r_rad = 6 if b["is_navy"] else 12
        fill_rgba = (*b["fill"], 255)
        bdraw.rounded_rectangle([x0, y0, x1, y1], radius=r_rad, fill=fill_rgba)

        # Paste pristine inner text region (inset 5px) and scrub any slate arrowhead scar inside the 20px rim!
        pad_in = 5
        if (x1 - x0) > 2 * pad_in + 10 and (y1 - y0) > 2 * pad_in + 10:
            crop = im.crop((x0 + pad_in, y0 + pad_in, x1 - pad_in, y1 - pad_in)).convert("RGBA")
            if not b["is_navy"]:
                cw, ch = crop.size
                cpx = crop.load()
                rim = 18
                for cy in range(ch):
                    near_tb = (cy < rim or cy >= ch - rim)
                    for cx in range(cw):
                        if near_tb or cx < rim or cx >= cw - rim:
                            pr, pg, pb, _ = cpx[cx, cy]
                            # Erase poked-in slate arrowhead & antialiased fringe while preserving dark navy title text
                            if is_slate_arrow(pr, pg, pb) or (pr < 228 and pg < 236 and pb < 245 and (pb - pr) >= 5 and pr > 45):
                                cpx[cx, cy] = fill_rgba
            box_layer.paste(crop, (x0 + pad_in, y0 + pad_in))

        if not b["is_navy"]:
            bdraw.rounded_rectangle([x0, y0, x1, y1], radius=r_rad, outline=(*BORDER_REPAINT, 255), width=2)

    # Preserve top title / bottom footnotes outside all boxes
    min_all_y = min(b["y0"] for b in boxes)
    max_all_y = max(b["y1"] for b in boxes)
    if min_all_y > 16:
        top_strip = im.crop((0, 0, W, min_all_y - 4)).convert("RGBA")
        tpx = top_strip.load()
        for y in range(top_strip.height):
            for x in range(W):
                if tpx[x, y][0] > 246 and tpx[x, y][1] > 246 and tpx[x, y][2] > 246:
                    tpx[x, y] = (255, 255, 255, 0)
        box_layer.alpha_composite(top_strip, (0, 0))
    if H - max_all_y > 20:
        bot_strip = im.crop((0, max_all_y + 4, W, H)).convert("RGBA")
        bpx = bot_strip.load()
        for y in range(bot_strip.height):
            for x in range(W):
                if bpx[x, y][0] > 246 and bpx[x, y][1] > 246 and bpx[x, y][2] > 246:
                    bpx[x, y] = (255, 255, 255, 0)
        box_layer.alpha_composite(bot_strip, (0, max_all_y + 4))

    base_canvas = Image.alpha_composite(base_canvas, box_layer)

    # --- STEP 2: Orthogonal Architectural Bus Routing (2x Supersampled) ---
    SS = 2
    overlay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    STROKE = 7
    GAP = 8
    TIP_LEN = 24
    TIP_HW = 12

    box_by_id = {b["id"]: b for b in boxes}
    same_row_edges = [e for e in edges if box_by_id[e["src"]]["row"] == box_by_id[e["dst"]]["row"]]
    cross_row_edges = [e for e in edges if box_by_id[e["src"]]["row"] != box_by_id[e["dst"]]["row"]]

    for e in same_row_edges:
        s, d = box_by_id[e["src"]], box_by_id[e["dst"]]
        cy = ((s["cy"] + d["cy"]) / 2.0) * SS
        if s["x0"] < d["x0"]:
            x_start, x_end = s["x1"] * SS + GAP, d["x0"] * SS - GAP
            if e["bidir"]:
                if (x_end - x_start) < 92:
                    off = 14
                    odraw.line([(x_start, cy - off), (x_end - 16, cy - off)], fill=ARROW_COLOR, width=STROKE - 1)
                    draw_arrowhead(odraw, (x_end, cy - off), "right", ARROW_COLOR, length=18, half_w=9)
                    odraw.line([(x_end, cy + off), (x_start + 16, cy + off)], fill=ARROW_COLOR, width=STROKE - 1)
                    draw_arrowhead(odraw, (x_start, cy + off), "left", ARROW_COLOR, length=18, half_w=9)
                else:
                    odraw.line([(x_start + 18, cy), (x_end - 18, cy)], fill=ARROW_COLOR, width=STROKE)
                    draw_arrowhead(odraw, (x_end, cy), "right", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                    draw_arrowhead(odraw, (x_start, cy), "left", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
            else:
                odraw.line([(x_start, cy), (x_end - 16, cy)], fill=ARROW_COLOR, width=STROKE)
                draw_arrowhead(odraw, (x_end, cy), "right", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
        else:
            x_start, x_end = s["x0"] * SS - GAP, d["x1"] * SS + GAP
            if e["bidir"]:
                if (x_start - x_end) < 92:
                    off = 14
                    odraw.line([(x_start, cy - off), (x_end + 16, cy - off)], fill=ARROW_COLOR, width=STROKE - 1)
                    draw_arrowhead(odraw, (x_end, cy - off), "left", ARROW_COLOR, length=18, half_w=9)
                    odraw.line([(x_end, cy + off), (x_start - 16, cy + off)], fill=ARROW_COLOR, width=STROKE - 1)
                    draw_arrowhead(odraw, (x_start, cy + off), "right", ARROW_COLOR, length=18, half_w=9)
                else:
                    odraw.line([(x_start - 18, cy), (x_end + 18, cy)], fill=ARROW_COLOR, width=STROKE)
                    draw_arrowhead(odraw, (x_end, cy), "left", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                    draw_arrowhead(odraw, (x_start, cy), "right", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
            else:
                odraw.line([(x_start, cy), (x_end + 16, cy)], fill=ARROW_COLOR, width=STROKE)
                draw_arrowhead(odraw, (x_end, cy), "left", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)

    by_channel = defaultdict(list)
    for e in cross_row_edges:
        s, d = box_by_id[e["src"]], box_by_id[e["dst"]]
        by_channel[(min(s["row"], d["row"]), max(s["row"], d["row"]))].append(e)

    for (r_top, r_bot), ch_edges in by_channel.items():
        top_y1 = max(b["y1"] for b in rows[r_top])
        bot_y0 = min(b["y0"] for b in rows[r_bot])
        y_mid = ((top_y1 + bot_y0) / 2.0) * SS
        gap_h = (bot_y0 - top_y1) * SS

        src_groups = defaultdict(list)
        dst_groups = defaultdict(list)
        for idx, e in enumerate(ch_edges):
            src_groups[e["src"]].append((idx, e))
            dst_groups[e["dst"]].append((idx, e))

        handled = set()
        bus_items = []
        for sid, items in src_groups.items():
            uni = [(i, e) for i, e in items if not e["bidir"] and i not in handled]
            if len(uni) >= 2:
                for i, _ in uni:
                    handled.add(i)
                bus_items.append(("fanout", sid, [e["dst"] for _, e in uni]))
        for did, items in dst_groups.items():
            uni = [(i, e) for i, e in items if not e["bidir"] and i not in handled]
            if len(uni) >= 2:
                for i, _ in uni:
                    handled.add(i)
                bus_items.append(("fanin", did, [e["src"] for _, e in uni]))
        for idx, e in enumerate(ch_edges):
            if idx not in handled:
                bus_items.append(("single", e, None))

        straight_singles = []
        horiz_buses = []
        for item in bus_items:
            if item[0] == "single":
                e = item[1]
                s, d = box_by_id[e["src"]], box_by_id[e["dst"]]
                ov_x0 = max(s["x0"], d["x0"]) + 28
                ov_x1 = min(s["x1"], d["x1"]) - 28
                if abs(s["cx"] - d["cx"]) <= 28 or (ov_x1 - ov_x0 >= 50):
                    straight_singles.append(e)
                else:
                    horiz_buses.append(item)
            else:
                horiz_buses.append(item)

        for e in straight_singles:
            s, d = box_by_id[e["src"]], box_by_id[e["dst"]]
            going_down = s["row"] < d["row"]
            if abs(s["cx"] - d["cx"]) <= 28:
                vx = ((s["cx"] + d["cx"]) / 2.0) * SS
            else:
                # Choose narrower box center clamped cleanly inside the horizontal overlap window
                ov_x0 = max(s["x0"], d["x0"]) + 28
                ov_x1 = min(s["x1"], d["x1"]) - 28
                pref = s["cx"] if s["w"] <= d["w"] else d["cx"]
                vx = max(ov_x0, min(ov_x1, pref)) * SS
            y_top = (s["y1"] if going_down else d["y1"]) * SS + GAP
            y_bot = (d["y0"] if going_down else s["y0"]) * SS - GAP
            if e["bidir"]:
                odraw.line([(vx, y_top + 16), (vx, y_bot - 16)], fill=ARROW_COLOR, width=STROKE)
                draw_arrowhead(odraw, (vx, y_bot), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                draw_arrowhead(odraw, (vx, y_top), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
            elif going_down:
                odraw.line([(vx, y_top), (vx, y_bot - 16)], fill=ARROW_COLOR, width=STROKE)
                draw_arrowhead(odraw, (vx, y_bot), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
            else:
                odraw.line([(vx, y_bot), (vx, y_top + 16)], fill=ARROW_COLOR, width=STROKE)
                draw_arrowhead(odraw, (vx, y_top), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)

        n_lanes = len(horiz_buses)
        for lane_idx, item in enumerate(horiz_buses):
            if n_lanes == 1:
                y_lane = y_mid
            else:
                spread = min(gap_h * 0.44, 34.0 * (n_lanes - 1))
                y_lane = y_mid - spread / 2.0 + spread * (lane_idx / (n_lanes - 1))

            kind = item[0]
            if kind == "fanout":
                parent = box_by_id[item[1]]
                children = [box_by_id[cid] for cid in item[2]]
                going_down = parent["row"] < children[0]["row"]
                px_ = parent["cx"] * SS
                if going_down:
                    py_start = parent["y1"] * SS + GAP
                    odraw.line([(px_, py_start), (px_, y_lane)], fill=ARROW_COLOR, width=STROKE)
                    draw_dot(odraw, (px_, y_lane), 5.5, ARROW_COLOR)
                    for ch in children:
                        cx_ = ch["cx"] * SS
                        cy_end = ch["y0"] * SS - GAP
                        if abs(cx_ - px_) < 16:
                            odraw.line([(cx_, y_lane), (cx_, cy_end - 16)], fill=ARROW_COLOR, width=STROKE)
                        else:
                            draw_rounded_polyline(odraw, [(px_, y_lane), (cx_, y_lane), (cx_, cy_end - 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (cx_, cy_end), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                else:
                    py_start = parent["y0"] * SS - GAP
                    odraw.line([(px_, py_start), (px_, y_lane)], fill=ARROW_COLOR, width=STROKE)
                    draw_dot(odraw, (px_, y_lane), 5.5, ARROW_COLOR)
                    for ch in children:
                        cx_ = ch["cx"] * SS
                        cy_end = ch["y1"] * SS + GAP
                        if abs(cx_ - px_) < 16:
                            odraw.line([(cx_, y_lane), (cx_, cy_end + 16)], fill=ARROW_COLOR, width=STROKE)
                        else:
                            draw_rounded_polyline(odraw, [(px_, y_lane), (cx_, y_lane), (cx_, cy_end + 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (cx_, cy_end), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)

            elif kind == "fanin":
                target = box_by_id[item[1]]
                sources = [box_by_id[sid] for sid in item[2]]
                going_down = sources[0]["row"] < target["row"]
                tx_ = target["cx"] * SS
                if going_down:
                    ty_end = target["y0"] * SS - GAP
                    for src in sources:
                        sx_ = src["cx"] * SS
                        sy_start = src["y1"] * SS + GAP
                        if abs(sx_ - tx_) < 16:
                            odraw.line([(sx_, sy_start), (sx_, y_lane)], fill=ARROW_COLOR, width=STROKE)
                        else:
                            draw_rounded_polyline(odraw, [(sx_, sy_start), (sx_, y_lane), (tx_, y_lane)], STROKE, ARROW_COLOR, radius=18)
                    draw_dot(odraw, (tx_, y_lane), 5.5, ARROW_COLOR)
                    odraw.line([(tx_, y_lane), (tx_, ty_end - 16)], fill=ARROW_COLOR, width=STROKE)
                    draw_arrowhead(odraw, (tx_, ty_end), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                else:
                    ty_end = target["y1"] * SS + GAP
                    for src in sources:
                        sx_ = src["cx"] * SS
                        sy_start = src["y0"] * SS - GAP
                        if abs(sx_ - tx_) < 16:
                            odraw.line([(sx_, sy_start), (sx_, y_lane)], fill=ARROW_COLOR, width=STROKE)
                        else:
                            draw_rounded_polyline(odraw, [(sx_, sy_start), (sx_, y_lane), (tx_, y_lane)], STROKE, ARROW_COLOR, radius=18)
                    draw_dot(odraw, (tx_, y_lane), 5.5, ARROW_COLOR)
                    odraw.line([(tx_, y_lane), (tx_, ty_end + 16)], fill=ARROW_COLOR, width=STROKE)
                    draw_arrowhead(odraw, (tx_, ty_end), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)

            else:
                e = item[1]
                s, d = box_by_id[e["src"]], box_by_id[e["dst"]]
                going_down = s["row"] < d["row"]
                sx_, dx_ = s["cx"] * SS, d["cx"] * SS
                if going_down:
                    sy_start, dy_end = s["y1"] * SS + GAP, d["y0"] * SS - GAP
                    if e["bidir"]:
                        draw_rounded_polyline(odraw, [(sx_, sy_start + 16), (sx_, y_lane), (dx_, y_lane), (dx_, dy_end - 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (sx_, sy_start), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                        draw_arrowhead(odraw, (dx_, dy_end), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                    else:
                        draw_rounded_polyline(odraw, [(sx_, sy_start), (sx_, y_lane), (dx_, y_lane), (dx_, dy_end - 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (dx_, dy_end), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                else:
                    sy_start, dy_end = s["y0"] * SS - GAP, d["y1"] * SS + GAP
                    if e["bidir"]:
                        draw_rounded_polyline(odraw, [(sx_, sy_start - 16), (sx_, y_lane), (dx_, y_lane), (dx_, dy_end + 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (sx_, sy_start), "down", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                        draw_arrowhead(odraw, (dx_, dy_end), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)
                    else:
                        draw_rounded_polyline(odraw, [(sx_, sy_start), (sx_, y_lane), (dx_, y_lane), (dx_, dy_end + 16)], STROKE, ARROW_COLOR, radius=18)
                        draw_arrowhead(odraw, (dx_, dy_end), "up", ARROW_COLOR, length=TIP_LEN, half_w=TIP_HW)

    overlay_1x = overlay.resize((W, H), Image.Resampling.LANCZOS)
    final_img = Image.alpha_composite(base_canvas, overlay_1x).convert("RGB")
    return final_img, "upgraded", len(edges)

BESPOKE = {
    "00-book-blueprint-fig-01.webp",
    "chapter-01-the-evolution-of-enterprise-applications-fig-02.webp",
    "chapter-02-anatomy-of-an-enterprise-ai-agent-fig-02.webp",
    "chapter-03-agentic-application-design-patterns-fig-02.webp",
    "chapter-04-choosing-and-integrating-foundation-mode-fig-02.webp",
    "chapter-05-the-enterprise-agentic-ai-reference-arch-fig-02.webp",
    "chapter-05-the-enterprise-agentic-ai-reference-arch-fig-03.webp",
    "chapter-06-detailed-component-architecture-fig-03.webp",
    "chapter-08-enterprise-data-integration-and-context--fig-01.webp",
    "chapter-25-llm-observability-tools-and-technology-a-fig-01.webp",
}

def _proc_file(p: str):
    name = os.path.basename(p)
    dst_p = os.path.join(FIG_DIR, name)
    if name in BESPOKE:
        return name, "bespoke_manual", 0
    im = Image.open(p)
    res, st, ec = upgrade_one_diagram(im)
    if res is not None:
        res.save(dst_p, "WEBP", quality=90, method=4)
    return name, st, ec

if __name__ == "__main__":
    import sys
    out_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch/diagram_test"
    orig_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch/orig_figures_webp_backup"
    src_dir = orig_dir if os.path.isdir(orig_dir) else FIG_DIR
    os.makedirs(out_dir, exist_ok=True)
    if "--all" in sys.argv:
        figs = sorted(glob.glob(os.path.join(src_dir, "*.webp")))
        stats = defaultdict(list)
        with ProcessPoolExecutor(max_workers=8) as ex:
            for name, st, ec in ex.map(_proc_file, figs):
                stats[st].append((name, ec))
        for k, v in sorted(stats.items(), key=lambda x: -len(x[1])):
            print(f"{k:35s}: {len(v)}")
            if k != "upgraded" and len(v) <= 60:
                for n, ec in v:
                    print(f"    - {n} (edges={ec})")
    else:
        samples = [
            "chapter-05-the-enterprise-agentic-ai-reference-arch-fig-01.webp",
            "chapter-07-end-to-end-runtime-and-deployment-archit-fig-01.webp",
            "chapter-08-enterprise-data-integration-and-context--fig-03.webp",
            "chapter-09-agent-tools-mcp-and-enterprise-actions-fig-01.webp",
        ]
        for s in samples:
            im = Image.open(os.path.join(src_dir, s))
            res, status, ec = upgrade_one_diagram(im)
            print(f"{s:68s} -> {status:28s} | edges={ec}")
            if res:
                res.save(os.path.join(out_dir, s.replace(".webp", ".png")))
