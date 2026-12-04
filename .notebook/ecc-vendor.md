# ECC vendor

Updated: 2026-12-03
Entry point: `third_party/ecc/AGENTS.md`

- Fact: `affaan-m/ECC` `main` `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` (2.2.3, MIT, Copyright (c) 2026 Affaan Mustafa) está copiado em `third_party/ecc/`. Não é submodule. Os arquivos upstream não foram editados.
- Decision: o portão `quality/prepush` ignora `third_party/`. O `package.json` upstream usa `engines.node` `>=18` e faixas, que o gate trataria como código deste repositório.
- Limit: nenhuma skill, hook ou agente do ECC foi instalado em `00_skills/` nem em `.agents/skills/`. O mapa de leitura fica fora do git, no documento de projeto `ecc-mapeamento.md`.
