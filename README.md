# Processamento Digital de Imagens

## Descrição

Este projeto foi desenvolvido para a disciplina de Processamento Digital de Imagens e contempla a implementação de diferentes técnicas de manipulação e análise de imagens utilizando Python e a biblioteca OpenCV.

O trabalho aborda conceitos fundamentais de processamento espacial e processamento no domínio da frequência, incluindo agrupamento de níveis de cinza, detecção de objetos por subtração de imagens, filtragem de realce e aplicação do Teorema da Convolução.

---

## Funcionalidades Implementadas

### 1. Agrupamento de Tons de Cinza (Clusterização)

Esta funcionalidade realiza:

* Conversão de uma imagem colorida para tons de cinza;
* Agrupamento dos níveis de cinza em blocos de 4 níveis;
* Redução da quantidade de níveis de intensidade da imagem.

Exemplo:

* Imagem original: 256 níveis de cinza;
* Agrupamento de 4 em 4 níveis;
* Imagem resultante: até 64 níveis de cinza.

Objetivo:

* Demonstrar a redução da resolução tonal da imagem.

---

### 2. Detecção de Corpo por Subtração de Imagens

Esta funcionalidade realiza:

1. Leitura de duas imagens:

   * Imagem de fundo (background);
   * Imagem contendo uma pessoa.

2. Conversão das imagens para tons de cinza;

3. Aplicação da operação de subtração entre as imagens;

4. Binarização da imagem resultante utilizando um limiar definido empiricamente;

5. Identificação da região correspondente ao corpo detectado;

6. Desenho de um retângulo vermelho envolvendo a área identificada.

Objetivo:

* Demonstrar uma técnica simples de detecção de movimento e segmentação de objetos.

---

### 3. Implementação do Filtro High-Boost

Esta funcionalidade implementa manualmente o filtro High-Boost.

Etapas:

1. Aplicação de suavização na imagem;
2. Obtenção da máscara de detalhes;
3. Amplificação da máscara;
4. Soma da máscara amplificada à imagem original.

Além disso, o resultado é comparado com:

* Filtro Passa-Alta tradicional.

Objetivo:

* Avaliar o ganho de nitidez proporcionado pelo filtro High-Boost.

---

### 4. Comparação entre Convolução Espacial e Domínio da Frequência

Esta funcionalidade demonstra o conceito do Teorema da Convolução.

São realizadas duas abordagens:

#### Domínio Espacial

Aplicação direta do filtro utilizando convolução sobre a imagem.

#### Domínio da Frequência

1. Transformada de Fourier da imagem;
2. Transformada de Fourier do filtro;
3. Multiplicação dos espectros;
4. Transformada inversa.

O programa mede:

* Tempo de execução da convolução espacial;
* Tempo de execução no domínio da frequência.

Objetivo:

* Comparar o desempenho computacional entre as duas abordagens.

---

## Estrutura do Projeto

```text
Projeto/
│
├── imagens/
│   ├── imagem_colorida.jpg
│   ├── background.jpg
│   └── pessoa.jpg
│
├── src/
│   ├── clusterizacao.py
│   ├── subtracao.py
│   ├── highboost.py
│   └── convolucao_frequencia.py
│
├── resultados/
│
├── README.txt
│
└── RelatórioDaAtividade.md
```

---

## Tecnologias Utilizadas

* Python 3.x
* OpenCV
* NumPy
* Matplotlib
* SciPy

---

## Instalação

Instale as dependências utilizando:

```bash
pip install -r requirements.txt
```

Ou individualmente:

```bash
pip install opencv-python numpy matplotlib scipy
```

---

## Como Executar

### Clusterização

```bash
python clusterizacao.py
```

### Subtração de Imagens

```bash
python subtracao.py
```

### Filtro High-Boost

```bash
python highboost.py
```

### Convolução x Domínio da Frequência

```bash
python convolucao_frequencia.py
```

---

## Resultados Esperados

O programa deverá gerar imagens e informações que permitam:

* Visualizar a redução dos níveis de cinza;
* Identificar a região correspondente ao corpo detectado;
* Comparar visualmente o filtro High-Boost e o filtro Passa-Alta;
* Comparar os tempos de execução da convolução espacial e da convolução no domínio da frequência.

---

## Análises Realizadas

### Clusterização

Avaliação da perda de detalhes decorrente da redução dos níveis de cinza.

### Subtração de Imagens

Avaliação da eficiência da segmentação baseada em diferença entre imagens.

### High-Boost

Comparação do ganho de nitidez obtido em relação ao filtro passa-alta.

### Teorema da Convolução

Comparação dos tempos de execução e análise do ganho computacional proporcionado pelo processamento no domínio da frequência.

---

## Entregáveis

* Código-fonte completo;
* Executável do programa;
* README contendo instruções de execução;
* Vídeo demonstrando o funcionamento;
* Relatório contendo resultados, análises e comparações (opcional para trabalho em dupla).
