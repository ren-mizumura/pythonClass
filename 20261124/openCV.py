import cv2
from matplotlib import pyplot as plt

# 画像を読み込む
image = cv2.imread("./img/dog.jpg")

# BGRのチャンネル並びをRGBの並びに変更(matplotlibで結果を表示するため)
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 画像を時計回りに90°回転する
rotated_cw90 = cv2.rotate(rgb_image, cv2.ROTATE_90_CLOCKWISE)

# 画像を180°回転する
rotated_180 = cv2.rotate(rgb_image, cv2.ROTATE_180)

# 画像を反時計回りに90°回転する
rotated_ccw90 = cv2.rotate(rgb_image, cv2.ROTATE_90_COUNTERCLOCKWISE)

# 結果の可視化
plt.rcParams["figure.figsize"] = [12,6]                             # 表示領域のアスペクト比を設定
title = "cv2.rotate: codevace.com"
plt.figure(title)                                                   # ウィンドウタイトルを設定
plt.subplots_adjust(left=0.05, right=0.95, bottom=0.05, top=0.95)   # 余白を設定

plt.subplot(231)                                                    # 2行3列の1番目の領域にプロットを設定
plt.imshow(rgb_image)                                               # 入力画像を表示
plt.title("Original Image")                                         # 画像タイトル設定
plt.axis("off")                                                     # 軸目盛、軸ラベルを消す

plt.subplot(234)                                                    # 2行3列の4番目の領域にプロットを設定
plt.imshow(rotated_cw90)                                            # 時計回りに90°回転した画像を表示
plt.title("cv2.ROTATE_90_CLOCKWISE")                                # 画像タイトル設定
plt.axis("off")                                                     # 軸目盛、軸ラベルを消す

plt.subplot(235)                                                    # 2行3列の5番目の領域にプロットを設定
plt.imshow(rotated_180)                                             # 180°回転した画像を表示
plt.title("cv2.ROTATE_90_CLOCKWISE")                                # 画像タイトル設定
plt.axis("off")                                                     # 軸目盛、軸ラベルを消す

plt.subplot(236)                                                    # 2行3列の6番目の領域にプロットを設定
plt.imshow(rotated_ccw90)                                           # 反時計回りに90°回転した画像を表示
plt.title("cv2.ROTATE_90_COUNTERCLOCKWISE")                         # 画像タイトル設定
plt.axis("off")                                                     # 軸目盛、軸ラベルを消す

plt.show()