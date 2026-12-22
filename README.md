# Avaliador de Marcenaria

Aplicativo local para conferir tecnicamente projetos de móveis planejados e marcenaria.

## O que já funciona nesta primeira versão

- Interface desktop simples para Windows, feita com Tkinter.
- Abertura de projetos no formato JSON, com medidas em milímetros.
- Verificação inicial de colisões entre peças retangulares alinhadas aos eixos.
- Identificação de IDs de peças duplicados.
- Exportação de relatório HTML, que pode ser aberto no navegador e impresso como PDF.

**Limite importante:** esta versão ainda não lê arquivos SketchUp (.skp), não verifica dobradiças, corrediças, abertura de portas/gavetas, ferragens, cotas de desenho ou regras completas de fabricação. Um resultado sem alertas não significa aprovação integral do móvel.

## Como executar no Windows

1. Instale Python 3.10 ou superior, marcando "Add Python to PATH" durante a instalação.
2. Baixe o repositório pelo botão **Code > Download ZIP** e extraia a pasta.
3. Dê dois cliques em `run_windows.bat`.
4. Na janela do programa, clique em **Abrir projeto JSON** e selecione `examples/armario_exemplo.json`.
5. O exemplo contém uma colisão proposital para demonstrar o funcionamento.
6. Para gerar o relatório, clique em **Exportar relatório HTML**. Abra o arquivo no navegador e use **Imprimir > Salvar como PDF**.

O inicializador cria um ambiente Python local e instala o projeto. Não é necessário instalar SketchUp para testar esta etapa.

## Formato de entrada

Cada peça é representada por uma caixa retangular alinhada aos eixos X, Y e Z. Todas as medidas e coordenadas devem estar em milímetros.

```json
{
  "name": "Armário",
  "units": "mm",
  "parts": [
    {
      "id": "LATERAL-01",
      "name": "Lateral esquerda",
      "origin": {"x": 0, "y": 0, "z": 0},
      "width": 18,
      "depth": 550,
      "height": 720,
      "material": "MDF 18 mm"
    }
  ]
}
```

- `origin`: canto inferior de referência da peça, em X, Y e Z.
- `width`: dimensão no eixo X.
- `depth`: dimensão no eixo Y.
- `height`: dimensão no eixo Z.

## Desenvolvimento

- `src/avaliador/`: motor de validação e interface.
- `tests/`: testes automatizados.
- `docs/`: especificações e plano.
- `examples/`: projetos de exemplo.

A integração direta com SketchUp e uma extensão Ruby ficam para uma etapa posterior. O núcleo está sendo mantido independente do SketchUp para não exigir licença durante o desenvolvimento.
