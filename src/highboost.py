import cv2
import numpy as np
import matplotlib.pyplot as plt

# ============================
# LEITURA DA IMAGEM
# ============================

img = cv2.imread('../imagens/imagemEx3-4.jpg', 0)

# ============================
# FILTRO PASSA-ALTA
# ============================

kernel_passa_alta = np.array([
    [-1,-1,-1],
    [-1, 8,-1],
    [-1,-1,-1]
])

passa_alta = cv2.filter2D(img, -1, kernel_passa_alta)

# ============================
# HIGH BOOST
# ============================

def high_boost(imagem, k=2.0):

    borrada = cv2.GaussianBlur(imagem,(5,5),0)

    mascara = cv2.subtract(imagem,borrada)

    resultado = cv2.addWeighted(imagem,1.0,
                                mascara,k,
                                0)

    return resultado

highboost = high_boost(img,2)

# ============================
# SALVAMENTO DAS IMAGENS
# ============================

cv2.imwrite('../imagens/passa_altaEx3.jpg', passa_alta)
cv2.imwrite('../imagens/highboostEx3.jpg', highboost)

# ============================
# EXIBIÇÃO
# ============================

plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.imshow(img,cmap='gray')
plt.title("Original")

plt.subplot(1,3,2)
plt.imshow(passa_alta,cmap='gray')
plt.title("Passa-Alta")

plt.subplot(1,3,3)
plt.imshow(highboost,cmap='gray')
plt.title("High-Boost")

plt.show()
