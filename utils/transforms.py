import cv2
import numpy as np


def rotate_image(img: np.ndarray, degrees: int) -> np.ndarray:
    """Rotate image by given degrees, expanding canvas to fit."""
    if degrees == 0:
        return img
    h, w = img.shape[:2]
    cx, cy = w // 2, h // 2
    M = cv2.getRotationMatrix2D((cx, cy), -degrees, 1.0)
    cos, sin = abs(M[0, 0]), abs(M[0, 1])
    new_w = int(h * sin + w * cos)
    new_h = int(h * cos + w * sin)
    M[0, 2] += (new_w / 2) - cx
    M[1, 2] += (new_h / 2) - cy
    return cv2.warpAffine(img, M, (new_w, new_h))


def flip_image(img: np.ndarray, flip_h: bool, flip_v: bool) -> np.ndarray:
    """Flip image horizontally and/or vertically."""
    if flip_h:
        img = cv2.flip(img, 1)
    if flip_v:
        img = cv2.flip(img, 0)
    return img


def shear_translate_image(
    img: np.ndarray,
    shear_x: float,
    shear_y: float,
    trans_x: int,
    trans_y: int,
) -> np.ndarray:
    """Apply shear and translation via affine transform."""
    h, w = img.shape[:2]
    M = np.float32([
        [1,       shear_x, trans_x],
        [shear_y, 1,       trans_y],
    ])
    new_w = int(w + abs(shear_x) * h + abs(trans_x))
    new_h = int(h + abs(shear_y) * w + abs(trans_y))
    return cv2.warpAffine(img, M, (new_w, new_h))


def crop_image(
    img: np.ndarray,
    top: int,
    bottom: int,
    left: int,
    right: int,
) -> np.ndarray:
    """Crop pixels from each side. Clamps to prevent empty result."""
    h, w = img.shape[:2]
    y1 = max(0, top)
    y2 = max(y1 + 1, h - bottom)
    x1 = max(0, left)
    x2 = max(x1 + 1, w - right)
    return img[y1:y2, x1:x2]


def apply_all_transforms(img: np.ndarray, params: dict) -> np.ndarray:
    """Run all geometric transforms in order:
       Crop → Rotate → Flip → Shear & Translate
    """
    # 1. Crop
    if params.get("enable_crop"):
        img = crop_image(
            img,
            params.get("crop_top",   0),
            params.get("crop_bot",   0),
            params.get("crop_left",  0),
            params.get("crop_right", 0),
        )

    # 2. Rotate
    img = rotate_image(img, params.get("rotate_deg", 0))

    # 3. Flip
    img = flip_image(
        img,
        params.get("flip_h", False),
        params.get("flip_v", False),
    )

    # 4. Shear & Translate
    img = shear_translate_image(
        img,
        params.get("shear_x",  0.0),
        params.get("shear_y",  0.0),
        params.get("trans_x",  0),
        params.get("trans_y",  0),
    )

    return img