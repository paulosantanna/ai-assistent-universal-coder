# Estrategia de dados e treino

Nada neste procedimento inicia um job. `executed` nasce false e so muda com log de um job real, fora desta skill.

## Ledger

Cada fonte: `source_url`, `license`, `content_hash`, `eval_excluded` (true ou false), `retrieved_at`. Licenca ausente remove a fonte. Amostra de dado pessoal nao entra no repositorio; registre so a contagem do que foi descartado.

O conjunto de avaliacao tem hash proprio e intersecao vazia com os hashes de treino. Intersecao nao vazia e defeito.

## Objetivos

Pre-treino: objetivo (modelo causal de proximo token, salvo se o model card disser outro), `sequence_length`, `precision`, `checkpoint_every`, `abort_if`.

Pos-treino: SFT em demonstracoes que `boundary.classify` marcou `allow`. Preferencia e uma familia. DPO pode ser nomeado como metodo publicado; a classe de biblioteca TRL esta `uncertain` e nao se instancia.

## LoRA e QLoRA

Campos obrigatorios antes de qualquer adaptador: `rank`, `alpha`, `dropout`, `target_modules`. QLoRA acrescenta `base_quantization` lido do card ou `uncertain`.

Pinos: `transformers` 5.27.1, `datasets` 5.2.0, `peft` 0.22.0, `bitsandbytes` 0.51.0, `torch` 2.15.0. O par peft e bitsandbytes nao foi confirmado no changelog. Nao escreva o import cruzado.

Hugging Face aqui e o registro desses pacotes e o hub como fonte possivel. Download de peso nao e passo deste procedimento.

## Alinhamento

A spec lista as classes bloqueadas e a avaliacao que mede recusa. Remover a recusa esta fora do curriculo.

## Falhas

- Fonte sem licenca.
- Eval contaminado.
- Adaptador sem rank.
- `executed: true` sem id de job.

Aceite: ledger, disjuncao, campos do adaptador ou a frase de que nao ha adaptador, e `executed: false`.
