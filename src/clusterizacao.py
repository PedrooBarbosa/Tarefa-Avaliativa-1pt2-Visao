import cv2
import numpy as np

imagem = cv2.imread("../imagens/imagemEx1.jpg")

cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

pixels = cinza.reshape((-1, 1))
pixels = np.float32(pixels)

k = 64

criterio = (
    cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
    100,
    0.2
)

_, rotulos, centros = cv2.kmeans(
    pixels,
    k,
    None,
    criterio,
    10,
    cv2.KMEANS_RANDOM_CENTERS
)

centros = np.uint8(centros)

resultado = centros[rotulos.flatten()]
resultado = resultado.reshape(cinza.shape)

cv2.imwrite("../imagens/resultadoEx1.jpg", resultado)

cv2.imshow("Original", cinza)
cv2.imshow("Clusterizada", resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()