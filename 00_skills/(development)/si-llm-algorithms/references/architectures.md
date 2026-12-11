# Arquiteturas em 2026-12-11

O Transformer (atencao mais rede posicional mais FFN) continua sendo a base citada. Esta pagina nao diz que ele foi substituido.

## Verificado

- Multi-head Latent Attention (MLA) e DeepSeek Sparse Attention (DSA) estao no relatorio DeepSeek-V3.2, arXiv:2512.02556, submetido em 2025-12-02. DSA e uma selecao esparsa em cima de MLA, nao um bloco novo no lugar do Transformer. A pagina diz que o modelo mantem o backbone MoE.
- Mistura de especialistas esta no mesmo relatorio e na lista de modelos do release vLLM 0.35.0 (notacao de parametros ativos, por exemplo A17B). A contagem de um modelo novo sai do model card, nao desta pagina.
- O release vLLM 0.35.0 (2026-12-08) nomeia decodificacao especulativa (MTP, DSpark, DFlash/DFlash2, DFly) e um modelo de difusao servido (Nemotron Labs Diffusion 3B/8B). Isso prova que o servidor conhece essas familias. Nao descreve o bloco interno de cada uma.
- GQA/MQA aparecem no relatorio V3.2 como o modo MQA de MLA usado para instanciar DSA.

## Incerto

- Arquitetura interna do DeepSeek-V4.1. O release vLLM so registra suporte de serving em A100 e H100. O paper nao foi lido aqui.
- SSM ou Mamba como substituto de fronteira. Nenhuma fonte primaria de 2026 foi aberta nesta sessao que mostre essa substituicao. Nao afirme.
- Ativacao do FFN (SwiGLU ou outra) modelo a modelo. Nao foi rechecada em 2026-12-11.

## Aceite

Uma spec de arquitetura lista o bloco, a fonte e o status `verified` ou `uncertain`. Bloco sem fonte nao entra no desenho.
