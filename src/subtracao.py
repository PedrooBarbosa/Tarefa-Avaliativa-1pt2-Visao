import cv2
import numpy as np

background = cv2.imread("../imagens/backgroundEx2.jpeg")
pessoa = cv2.imread("../imagens/pessoaEx2.jpeg")

bg_gray = cv2.cvtColor(background, cv2.COLOR_BGR2GRAY)
pessoa_gray = cv2.cvtColor(pessoa, cv2.COLOR_BGR2GRAY)

diferenca = cv2.absdiff(pessoa_gray, bg_gray)

_, binaria = cv2.threshold(
    diferenca,
    20,
    255,
    cv2.THRESH_BINARY
)

kernel_limpeza = np.ones((5, 5), np.uint8)
kernel_fechamento = np.ones((31, 31), np.uint8)

binaria = cv2.morphologyEx(binaria, cv2.MORPH_OPEN, kernel_limpeza)

binaria = cv2.morphologyEx(binaria, cv2.MORPH_CLOSE, kernel_fechamento)

contornos, _ = cv2.findContours(
    binaria,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

if len(contornos) > 0:
    contornos_filtrados = [c for c in contornos if cv2.contourArea(c) > 5000]
    
    if len(contornos_filtrados) > 0:
        maior_contorno = max(
            contornos_filtrados,
            key=cv2.contourArea
        )

        x, y, w, h = cv2.boundingRect(
            maior_contorno
        )

        resultado = pessoa.copy()

        cv2.rectangle(
            resultado,
            (x, y),
            (x + w, y + h),
            (0, 0, 255),
            3
        )
    else:
        resultado = pessoa.copy()
else:
    resultado = pessoa.copy()

cv2.namedWindow("Resultado", cv2.WINDOW_NORMAL)
cv2.namedWindow("Subtracao", cv2.WINDOW_NORMAL)
cv2.namedWindow("Binaria", cv2.WINDOW_NORMAL)
    
cv2.imshow("Resultado", resultado)
cv2.imshow("Subtracao", diferenca)
cv2.imshow("Binaria", binaria)

cv2.imwrite("../imagens/subtracaoEx2.jpg", diferenca)
cv2.imwrite("../imagens/binariaEx2.jpg", binaria)
cv2.imwrite("../imagens/resultadoEx2.jpg", resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()