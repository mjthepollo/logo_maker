import cv2
import numpy as np

# 기준 색상들 (BGR)
main_color = np.array([242, 157, 41])  # #299DF2
white_color = np.array([255, 255, 255])  # 완전 흰색
tolerance = 25
tolerance_white = 25

# 정확한 BGR 색상 정의
replacement_main_colors = [
    (36, 191, 251),  # amber-400
    (68, 68, 239),  # red-500
    (252, 132, 192),  # purple-400
    (248, 189, 56),  # sky-400
    (53, 230, 163),  # lime-400
]
replacement_border_colors = [
    (11, 158, 245),  # amber-500
    (38, 38, 220),  # red-600
    (247, 85, 168),  # purple-500
    (233, 165, 14),  # sky-500
    (22, 204, 132),  # lime-500
]

# 이미지 불러오기
img = cv2.imread("original.png")

# tolerance 범위 계산
main_lower = np.clip(main_color - tolerance, 0, 255)
main_upper = np.clip(main_color + tolerance, 0, 255)
white_lower = np.clip(white_color - tolerance_white, 0, 255)
white_upper = np.clip(white_color + tolerance_white, 0, 255)

# 마스크 생성
main_mask = cv2.inRange(img, main_lower, main_upper)
white_mask = cv2.inRange(img, white_lower, white_upper)

# 전체 픽셀 위치
height, width = img.shape[:2]
all_indices = (np.arange(height)[:, None], np.arange(width)[None, :])
all_indices = np.meshgrid(*all_indices, indexing="ij")

# 마스크 위치 추출
main_indices = np.where(main_mask > 0)
white_indices = np.where(white_mask > 0)

# border = 전체 - main - white
border_mask = ~(main_mask.astype(bool) | white_mask.astype(bool))
border_indices = np.where(border_mask)

# 결과 이미지 생성
color_names = ["amber", "red", "purple", "sky", "lime"]

for i in range(5):
    modified = img.copy()
    modified[main_indices] = replacement_main_colors[i]
    modified[white_indices] = (255, 255, 255)
    modified[border_indices] = replacement_border_colors[i]
    cv2.imwrite(f"{color_names[i]}.png", modified)
