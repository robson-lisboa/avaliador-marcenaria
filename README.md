# Avaliador de Marcenaria

Aplicativo local para conferir tecnicamente projetos de móveis planejados e marcenaria.

## Objetivo

O programa atua como um segundo conferente do projeto feito pelo próprio usuário. Ele não substitui o projetista nem cria o móvel automaticamente: analisa os dados geométricos e as regras técnicas disponíveis, aponta possíveis problemas e gera um relatório.

## Primeira etapa

A primeira versão será construída para Windows, com Python e interface leve. O núcleo de validação será independente do SketchUp para não exigir uma licença específica durante o desenvolvimento.

### Verificações previstas no MVP

- dimensões gerais e dimensões das peças;
- espessuras e medidas ausentes ou inconsistentes;
- sobreposição e colisão entre componentes;
- folgas e espaço de abertura de portas e gavetas, quando os dados necessários forem fornecidos;
- identificação dos itens com problema;
- relatório técnico com achados, gravidade e recomendações.

## Entrada de projetos

A integração direta com arquivos `.skp` e uma extensão Ruby para SketchUp ficam para uma etapa posterior. Primeiro serão definidos formatos de intercâmbio verificáveis, para que o avaliador possa ser testado sem depender da versão ou licença do SketchUp.

## Estrutura planejada

- `src/avaliador/`: regras e motor de validação;
- `tests/`: testes automatizados;
- `docs/`: especificações e formatos de entrada;
- `examples/`: projetos de exemplo para validar o funcionamento.

## Status

Em desenvolvimento. As verificações serão adicionadas e testadas progressivamente; nenhuma análise será apresentada como concluída antes de existir implementação e teste correspondentes.
