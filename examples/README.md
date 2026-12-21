# Exemplos sintéticos

Templates e exemplos **sanitizados** de referência. Nenhum valor aqui é de produção:
tenants, projetos, snapshots e caminhos são fictícios (`tenant-example`,
`project-demo`, `ctx-example-0001`). Configurações reais de gateway, Tool Registry
e contexto vivem fora deste repositório.

- `orkestra.gateway.yaml` — estrutura do mapeamento perfil abstrato → modelo real por tenant (decisão D3).
- `orkestra.tools.yaml` — estrutura do Tool Registry por tenant (deny-by-default, least privilege).
- `subagent-envelope.example.json` — exemplo válido do envelope de subagente `1.0.0` (schema em `../schemas/`).

## Estrutura conceitual de contexto (`_AI_CONTEXT/`)

A camada de contexto por tenant/projeto é descrita conceitualmente nas docs
(`ARCHITECTURE_CORE.md`, `ACTIVE_SNAPSHOT.md` com teto de 100 linhas, `INDEX.md`,
`SYNC_PROTOCOL.md`, `archive/` com no máximo 10 snapshots). Nenhum snapshot real,
log de execução ou dado de projeto é publicado aqui — só a estrutura.
