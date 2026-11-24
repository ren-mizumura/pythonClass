#-*- coding:utf-8 -*-
import cv2
import numpy as np

# 入力画像を読み込み
img = cv2.imread("./img/pic_02.jpg")

# カスケード型識別器の読み込み
cascade = cv2.CascadeClassifier("./img/haarcascade_frontalface_default.xml")

# グレースケール変換のコメントアウトを解除して、img_01.jpgを変換します
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 顔領域の探索
face = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3, minSize=(30, 30))

# 顔領域を赤色の矩形で囲む
for (x, y, w, h) in face:
    cv2.rectangle(img, (x, y), (x + w, y+h), (0, 0, 200), 3)

# 結果の出力
cv2.imwrite("./img/output1.png", img)