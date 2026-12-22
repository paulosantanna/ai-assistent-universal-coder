# DeepSeek V4.1 — gaps e orçamento de 8 GiB na RTX 5080

Updated: 2026-12-18
Entry: `inference/model.py:sample()` e `.aeos/evidence/deepseek-v41-structure.json`
GPU medida: `nvidia-smi` → NVIDIA GeForce RTX 5080, 16303 MiB. Teto pedido: 8 GiB = 8192 MiB.

## Parâmetros

Catálogo de 96.085 tensores. Bytes de armazenamento não são parâmetros quando o dtype é I8 (FP4 empacotado, 2 valores por byte) ou F8_E8M0 (escala).

| dtype | armazenamento | elementos |
|---|---:|---:|
| F8_E4M3 | 190,00 GiB | 204,02 B pesos |
| I8 (FP4) | 259,45 GiB | 557,17 B pesos |
| BF16 | 3,68 GiB | 1,98 B pesos |
| F32 | 0,16 GiB | 0,04 B |
| F8_E8M0 | 21,94 GiB | 23,56 B escalas |

Pesos, sem as escalas: **763,21 B**. Armazenamento somado: **475,2 GiB**.

Uma camada normal ocupa 6,882 GiB porque guarda os 384 experts. As camadas 1 e 14 ocupam 101 GiB por causa do Engram. MTP: 2,470 / 2,397 / 2,520 GiB.

Por token o roteador usa 6 de 384 experts. O conjunto ativo das 40 camadas, só esses experts, soma cerca de 4,20 GiB de armazenamento, antes da atenção (4,80 GiB), do embedding (1,23 GiB) e da cabeça (1,23 GiB).

## O que cabe em 8192 MiB

O modelo inteiro não cabe. As camadas 1 e 14 não cabem. Duas camadas normais somam 13,76 GiB e não cabem.

Uma camada normal, com os 384 experts, ocupa **7047 MiB**. Entra no teto e sobram **1145 MiB** para o contexto CUDA e as ativações de um prompt curto. Somar o embedding (1259 MiB) a essa camada passa de 8192 MiB.

| fatia | armazenamento | dentro de 8192 MiB |
|---|---:|---|
| uma camada normal, 384 experts | 7047 MiB | sim; sobram 1145 MiB |
| atenção das 40 camadas | 4915 MiB | sim |
| atenção + embedding | 6175 MiB | sim |
| atenção + embedding + cabeça | 7434 MiB | pesos sim; sobram 758 MiB |
| três blocos MTP | 7564 MiB | pesos sim; sobram 628 MiB |
| experts ativos das 40 camadas (6 de 384) | 4301 MiB | sim, sozinhos |
| esses experts ativos + a atenção inteira | 9216 MiB | não |
| duas camadas normais | 13,76 GiB | não |
| camada 1 ou 14, com Engram | ~101 GiB | não |
| um expert roteado | 17,9 MiB | sim |
| parte densa de uma camada + 6 experts dela | ~0,26 GiB | sim |
| `layers.10.attn.wo_b.weight` | 42 M params FP8 | sim |

O teste que já existe e cabe com folga continua sendo o trainer dessa matriz. Uma camada inteira é a maior fatia coerente que ainda respeita os 8 GiB, desde que o prompt seja curto e o embedding fique de fora.

## Gaps que mudam confiabilidade

1. Pesos incompletos: 29/48 shards. Sem o arquivo, não há inferência confiável.
2. `sample()` em `inference/model.py` usa Gumbel-max com temperatura padrão 1,0. Temperatura 0 já escolhe `argmax`. É o caminho determinístico que o código tem.
3. A semente `33377335` em `generate.py` torna a amostragem repetível. Não torna a resposta independente do acaso enquanto a temperatura for maior que 0.
4. O checkout `main` de TileLang pode divergir do pino `tilelang==0.1.12`. DeepGEMM e FlashMLA no `main` não são os branches dos wheels pinados. Kernel diferente muda o número.
5. O contexto declarado é 1.048.576. O modo interativo corta em 65.536. O contrato de referência do modo arquivo usa 4.096. Raciocínio longo não foi medido aqui.
6. O trainer congela o shard, treina um LoRA e não grava de volta. Experts FP4 e Engram ficam de fora. Não há aprendizado durante a decodificação. Ligar um update online aumentaria estado e reduziria o determinismo.
7. Nenhuma eval local rodou neste mapa. Confiabilidade de raciocínio lógico pede a mesma pergunta com temperatura 0, antes de qualquer adapter.

SGLang documenta que o backend `dsv4` recusa inferência determinística e que a saída não é estável bit a bit entre composições de batch. Isso veio da documentação do SGLang nesta sessão, não de uma execução local.
