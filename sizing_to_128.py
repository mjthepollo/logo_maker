import os

from PIL import Image

# 원본 폴더와 저장 폴더 경로
input_folder = "sizing"
output_folder = "128"

# 출력 폴더 없으면 생성
os.makedirs(output_folder, exist_ok=True)

# 폴더 내 모든 PNG 파일 처리
for filename in os.listdir(input_folder):
    if filename.lower().endswith(".png"):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        # 이미지 크기 변경 (128x128)
        img_resized = img.resize((128, 128), Image.LANCZOS)

        # 파일명과 확장자 분리
        name, ext = os.path.splitext(filename)
        output_filename = f"{name}_128{ext}"

        # 저장
        output_path = os.path.join(output_folder, output_filename)
        img_resized.save(output_path, format="PNG")

        print(f"{filename} → {output_filename} 저장 완료")
