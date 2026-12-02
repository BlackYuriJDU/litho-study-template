# litho-study-template — README

Template de estudo do HtH. Um repo por estudo; código, CI e ledger juntos.

## Instanciar

1. Criar repo privado/público com este conteúdo.
2. Ajustar `CITATION.cff`, `README.md`, `corpus/studies/<id>.md`.
3. Preencher `research/hypotheses.md` **antes** de analisar.
4. Preencher `data/MANIFEST.json` com URL, bytes, md5, licença, data.
5. Rodar tudo no CI; nunca build local.

## Estrutura

```
.github/workflows/ci.yml
.devcontainer/devcontainer.json
pyproject.toml
src/litho_study/
tests/
data/MANIFEST.json
research/hypotheses.md
corpus/studies/<id>.md
corpus/evidence/evidence.jsonl
corpus/numbers.json
corpus/claims/<id>.md
validation/{validate_preflight.py,privacy_gate.py,license_gate.py}
reports/
README.md
CITATION.cff
PRIVACY.md
```

## Gates

`lint` · `type` · `test` · `validate` · `privacy` · `license` · `preflight` · `numbers`.

O `preflight.json` da raiz é um **fixture** para o CI do template; um estudo real substitui pelo preflight do estudo.

## Regra

`main` protegida; PR obrigatório; CI verde; 1 aprovação humana. Sem merge automático.

## Licença

Código MIT; texto CC-BY-4.0. Dados não são redistribuídos sem termo.
