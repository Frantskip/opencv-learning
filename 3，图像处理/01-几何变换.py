import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img1 = cv.imread('img.png')
cv.imshow('img1',img1)
cv.waitKey(0)
rows,cols = img1.shape[:2]
# 缩放
res = cv.resize(img1,(int(cols*0.5),int(rows*0.5)))

cv.imshow('res',res)
cv.waitKey(0)