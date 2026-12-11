"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Điền 2 hằng số theo KẾT QUẢ convention_probe.json (đừng đoán!), rồi hoàn thiện to_standard_box.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Kết quả thăm dò trên Qwen3-VL-4B (xem convention_probe.json -> inferred_scale / inferred_order)
# Đo trên endpoint của nhóm: norm1000/xyxy mean IoU 0.9464; giả thuyết kế tiếp norm1000/yxyx chỉ 0.1297.
INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    if INFERRED_SCALE not in ("norm1000", "relative01", "absolute_pixels"):
        raise ValueError("Chưa điền INFERRED_SCALE theo convention_probe.json")
    if INFERRED_ORDER not in ("xyxy", "yxyx"):
        raise ValueError("Chưa điền INFERRED_ORDER theo convention_probe.json")
    if raw_box is None or len(raw_box) != 4:
        raise ValueError(f"raw_box phải có đúng 4 số: {raw_box!r}")

    a, b, c, d = (float(v) for v in raw_box)
    x1, y1, x2, y2 = (a, b, c, d) if INFERRED_ORDER == "xyxy" else (b, a, d, c)

    if INFERRED_SCALE == "norm1000":
        sx = sy = 1.0
    elif INFERRED_SCALE == "relative01":
        sx = sy = 1000.0
    else:  # absolute_pixels: dùng kích thước ảnh server đã xử lý (processed_image_wh)
        if not img_w or not img_h:
            raise ValueError("absolute_pixels cần img_w, img_h > 0")
        sx, sy = 1000.0 / img_w, 1000.0 / img_h

    x1, x2 = sorted((x1 * sx, x2 * sx))
    y1, y2 = sorted((y1 * sy, y2 * sy))

    def clip(v):
        return round(min(1000.0, max(0.0, v)), 1)

    return [clip(x1), clip(y1), clip(x2), clip(y2)]
