# Relatório

## Introdução

Este projeto foi desenvolvido para a disciplina de **Processamento Digital de Imagens** com o objetivo de aplicar, na prática, diferentes técnicas de manipulação e análise de imagens utilizando a linguagem Python e as bibliotecas OpenCV, NumPy e Matplotlib.

Ao longo do trabalho foram implementadas quatro atividades que exploram conceitos importantes da área, incluindo redução de níveis de cinza, segmentação por subtração de imagens, filtros de realce e processamento no domínio da frequência utilizando a Transformada Rápida de Fourier (FFT2). Além da implementação das técnicas, também foi realizada uma análise dos resultados obtidos, comparando seus comportamentos e aplicações.

---

# Parte 1 – Agrupamento de Tons de Cinza

O primeiro experimento consistiu na conversão de uma imagem colorida para tons de cinza, seguida da redução da quantidade de níveis de intensidade através do agrupamento dos valores de quatro em quatro. Com essa técnica, uma imagem que originalmente poderia possuir até 256 níveis de cinza passa a apresentar aproximadamente 64 níveis distintos.

O principal objetivo dessa etapa foi demonstrar o processo de quantização da imagem e observar os efeitos da redução da resolução tonal.

### Resultados

Após a aplicação do algoritmo, verificou-se que a imagem manteve suas principais características visuais. Os objetos permaneceram facilmente identificáveis, porém houve redução da suavidade nas transições entre regiões claras e escuras devido à diminuição do número de níveis de intensidade.

### Análise

A clusterização demonstrou ser uma técnica eficiente para reduzir a quantidade de informações armazenadas sem comprometer significativamente a interpretação da imagem. Embora pequenos detalhes tenham sido perdidos, principalmente em regiões com variações suaves de intensidade, o resultado final permaneceu satisfatório para a maioria das aplicações.

---

# Parte 2 – Detecção de Corpo por Subtração de Imagens

Na segunda etapa foi implementada uma técnica simples de segmentação baseada na diferença entre duas imagens. Para isso, foi utilizada uma imagem contendo apenas o plano de fundo e outra contendo uma pessoa posicionada diante da mesma cena.

Após a conversão das imagens para tons de cinza, foi realizada a operação de subtração entre elas. Em seguida, aplicou-se um limiar definido empiricamente para eliminar pequenas diferenças provocadas por ruídos e iluminação. Por fim, foi identificado o maior objeto presente na imagem binária e desenhado um retângulo vermelho envolvendo a região correspondente ao corpo detectado.

### Resultados

A técnica conseguiu identificar corretamente a região correspondente à pessoa presente na cena, destacando apenas os pixels que sofreram alteração em relação ao plano de fundo.

### Análise

O método apresentou bom desempenho em ambientes onde a câmera permaneceu fixa e o fundo não sofreu alterações. A limiarização contribuiu para eliminar pequenas diferenças indesejadas, tornando a segmentação mais eficiente. Entretanto, mudanças de iluminação ou movimentação da câmera podem comprometer a precisão da técnica.

---

# Parte 3 – Comparação entre o Filtro Passa-Alta e o Filtro High-Boost

Nesta etapa foi desenvolvida uma implementação própria do filtro High-Boost e realizada sua comparação com um filtro passa-alta tradicional.

O filtro passa-alta foi utilizado para destacar apenas as componentes de alta frequência da imagem, evidenciando principalmente as bordas. Já o filtro High-Boost foi implementado por meio da suavização da imagem, geração da máscara de detalhes e posterior amplificação dessa máscara antes de sua soma com a imagem original.

### Resultados

O filtro passa-alta produziu uma imagem composta principalmente pelas bordas e detalhes da cena, eliminando grande parte das regiões homogêneas.

O filtro High-Boost preservou praticamente toda a imagem original, porém apresentou maior nitidez, tornando detalhes como contornos, texturas e pequenas variações de intensidade muito mais evidentes.

### Comparação

Os resultados mostraram que ambos os filtros atuam sobre as componentes de alta frequência da imagem, porém com objetivos diferentes. Enquanto o filtro passa-alta é indicado para destacar bordas, o filtro High-Boost busca melhorar a nitidez preservando as informações originais da imagem.

Visualmente, o High-Boost apresentou um resultado mais agradável e mais adequado para aplicações de realce.

---

# Parte 4 – Comparação entre Convolução Espacial e Domínio da Frequência

Na última etapa foi implementada a aplicação de um filtro de média utilizando duas abordagens distintas.

A primeira consistiu na aplicação direta do filtro por meio da convolução espacial utilizando a função `filter2D()` do OpenCV.

Na segunda abordagem foi utilizado o Teorema da Convolução, aplicando a Transformada Rápida de Fourier bidimensional (`fft2`) tanto na imagem quanto no filtro. Após a multiplicação dos espectros foi utilizada a transformada inversa (`ifft2`) para reconstrução da imagem filtrada.

Além da comparação visual entre os resultados, também foram medidos os tempos de execução de cada método.

### Resultados

As duas abordagens produziram imagens visualmente muito semelhantes, demonstrando que ambas realizam corretamente a operação de filtragem.

Nos testes realizados foram obtidos os seguintes tempos:

* Convolução espacial: **0,0099688 segundos**
* Domínio da frequência (FFT2): **0,1106569 segundos**

### Análise

Embora o Teorema da Convolução seja amplamente utilizado para reduzir o custo computacional de determinadas operações, os testes mostraram que, para a imagem utilizada e para um filtro de média 15×15, a convolução espacial apresentou menor tempo de execução.

Esse comportamento ocorre porque a função `filter2D()` do OpenCV é altamente otimizada, enquanto a abordagem utilizando FFT envolve etapas adicionais, como o cálculo da transformada da imagem, da transformada do filtro, da multiplicação dos espectros e da transformada inversa.

Ainda assim, os resultados confirmaram a equivalência entre os dois métodos, produzindo imagens praticamente idênticas.

---

# Conclusão

O desenvolvimento deste projeto permitiu aplicar diversos conceitos fundamentais do Processamento Digital de Imagens por meio de implementações práticas em Python.

A clusterização demonstrou como é possível reduzir a quantidade de níveis de intensidade de uma imagem mantendo sua interpretação visual. A técnica de subtração de imagens mostrou-se eficiente para segmentação de objetos em cenários estáticos. A comparação entre os filtros passa-alta e High-Boost evidenciou que o filtro High-Boost proporciona melhor qualidade visual ao reforçar detalhes sem eliminar as informações da imagem original.

Por fim, a implementação da convolução no domínio da frequência utilizando FFT2 confirmou, na prática, o funcionamento do Teorema da Convolução. Embora a convolução espacial tenha apresentado menor tempo de execução no ambiente utilizado, a comparação permitiu compreender as diferenças entre as duas abordagens e suas aplicações em processamento digital de imagens.

De modo geral, todos os objetivos propostos foram alcançados, proporcionando uma melhor compreensão das principais técnicas estudadas na disciplina.
