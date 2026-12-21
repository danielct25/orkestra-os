# Orkestra OS

Orkestra OS é propriedade de eklesy.co

Daniel Candido | Sr. Product Manager | AI Strategy

## Sobre

O Orkestra OS é uma esteira agêntica agnóstica para Product Management e SDLC agêntico: Discovery, Delivery e Operations em fluxo contínuo.

Pode ser configurado manualmente via chat em qualquer IA ou via integrações (MCP, LangGraph, n8n, Kafka, bots).

Este repositório é aberto (MIT) como estudo e estruturação do Orkestra OS: o objetivo é tornar o processo de AI-SDLC — esteira agêntica com roteamento, gates, HITL, evals e FinOps — mais conhecido, discutível e reutilizável. Configurações reais de tenant/produção vivem fora do repo; aqui ficam arquitetura, contratos e exemplos sintéticos. A conformidade é por desenho: DLP, trilha de auditoria e supervisão humana, considerando a LGPD e, conceitualmente, o marco brasileiro de IA em tramitação (PL 2.338/2023).

## Documentação

- [Documentação Completa v3.3.3](docs/orkestra-os-v3.3.md)
- [Patch v3.3.3 — roteamento Helium/Titanium, envelope de subagente e Self-Eval Gate](docs/v3.3.3-patch.md)
- [Changelog](CHANGELOG.md)
- [Exemplos sintéticos](examples/README.md) — templates de gateway/Tool Registry e envelope de subagente

A documentação inclui:

- 3 trilhas: Discovery, Delivery e Operations
- 8 etapas: NORTH, PROBE, GATE, BLUEPRINT, FORGE, ORBIT, PROOF, PULSE
- 13 skills e 42 micro-frameworks
- 3 marchas: Lean, Standard e Enterprise
- Regras, evals, Golden Dataset, Tool Registry, traço observável e FinOps
- Perfil abstrato `security-adversarial` e Security Gate do Revisor Crítico (adendo v3.3.1, §4.13)
- Padrão de HU como contrato: Mod. 1 e Mod. 2 do Trio de Produto, critérios de produto em tópicos sem tabelas, BDD e mensagens catalogadas (v3.3.2, §4.15)
- Binding recomendado Helium/Titanium dos perfis abstratos no gateway do tenant, envelope de subagente `1.0.0` (`schemas/subagent-envelope.schema.json`, `adapters/subagent_envelope.py`) e Self-Eval Gate com *partial retry* e escalonamento (v3.3.3, §4.16)

## Versão

v3.3.3 — versão vigente deste repositório (patch compatível sobre v3.3.2, 18/dez/2026).

---

Orkestra OS • AI Governance & FinOps at Scale | eklesy.co

## Veja também

- [Orkestra Bot Architecture v1.2-draft](https://github.com/danielct25/orkestra-bot-architecture)
- [Kit PM de IA](https://github.com/danielct25/kit-pm-ia) — templates para Product Managers de IA
