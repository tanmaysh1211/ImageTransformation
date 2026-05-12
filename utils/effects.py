import cv2
import numpy as np


def to_grayscale(img: np.ndarray) -> np.ndarray:
    """Convert to grayscale and back to 3-channel RGB for display."""
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)


def gaussian_blur(img: np.ndarray, ksize: int) -> np.ndarray:
    """Apply Gaussian blur. Kernel size is forced to be odd."""
    ksize = ksize if ksize % 2 == 1 else ksize + 1
    bgr     = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    blurred = cv2.GaussianBlur(bgr, (ksize, ksize), 0)
    return cv2.cvtColor(blurred, cv2.COLOR_BGR2RGB)


def canny_edge(img: np.ndarray, t1: int, t2: int) -> np.ndarray:
    """Detect edges using Canny algorithm, returned as 3-channel RGB."""
    gray  = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, t1, t2)
    return cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)


def to_hsv(img: np.ndarray) -> np.ndarray:
    """Convert image to HSV color space for display."""
    bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    return cv2.cvtColor(hsv, cv2.COLOR_BGR2RGB)


def to_lab(img: np.ndarray) -> np.ndarray:
    """Convert image to LAB color space for display."""
    bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2Lab)
    return cv2.cvtColor(lab, cv2.COLOR_BGR2RGB)


def apply_effect(img: np.ndarray, params: dict) -> np.ndarray:
    """Dispatch to the selected effect. Returns unchanged image for 'None'."""
    effect = params.get("effect", "None")

    if effect == "Grayscale":
        return to_grayscale(img)

    elif effect == "Gaussian Blur":
        return gaussian_blur(img, params.get("blur_ksize", 5))

    elif effect == "Canny Edge Detection":
        return canny_edge(
            img,
            params.get("canny_t1", 100),
            params.get("canny_t2", 200),
        )

    elif effect == "HSV":
        return to_hsv(img)

    elif effect == "LAB":
        return to_lab(img)

    return img  # "None" — pass through unchanged