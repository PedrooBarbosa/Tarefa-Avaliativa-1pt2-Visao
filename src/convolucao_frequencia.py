import cv2
import numpy as np
import matplotlib.pyplot as plt
import time

# ============================
# LEITURA DA IMAGEM
# ============================

img = cv2.imread('../imagens/imagemEx3-4.jpg', 0)

img = img.astype(np.float32)

# ============================
# FILTRO MÉDIA 15x15
# ============================

kernel = np.ones((15,15),dtype=np.float32)/225

# ==================================================
# MÉTODO 1 - CONVOLUÇÃO DIRETA
# ==================================================

inicio = time.perf_counter()

resultado_espacial = cv2.filter2D(
    img,
    -1,
    kernel
)

fim = time.perf_counter()

tempo_espacial = fim - inicio

# ==================================================
# MÉTODO 2 - FFT2
# ==================================================

inicio = time.perf_counter()

linhas, colunas = img.shape

kernel_padded = np.zeros_like(img)

kh, kw = kernel.shape

kernel_padded[:kh,:kw] = kernel

F = np.fft.fft2(img)

H = np.fft.fft2(kernel_padded)

G = F * H

resultado_freq = np.real(np.fft.ifft2(G))

fim = time.perf_counter()

tempo_freq = fim - inicio

# ==================================================
# RESULTADOS
# ==================================================

print("Tempo Convolução Espacial:")
print(tempo_espacial)

print("\nTempo FFT:")
print(tempo_freq)

print("\nGanho:")
print(tempo_espacial/tempo_freq)

# ==================================================
# SALVAMENTO DAS IMAGENS
# ==================================================

cv2.imwrite('../imagens/convolucao_espacialEx4.jpg', resultado_espacial)
cv2.imwrite('../imagens/convolucao_fft2Ex4.jpg', resultado_freq)

# ==================================================
# EXIBIÇÃO
# ==================================================

plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.imshow(img,cmap='gray')
plt.title("Original")

plt.subplot(1,3,2)
plt.imshow(resultado_espacial,cmap='gray')
plt.title("Convolução")

plt.subplot(1,3,3)
plt.imshow(resultado_freq,cmap='gray')
plt.title("FFT2")

plt.show()
