# Changelog — Orkestra OS

Orkestra OS é propriedade de eklesy.co

Daniel Candido | Sr. Product Manager | AI Strategy

## 2026-12-21 — Higiene de exemplos e abertura (sem mudança normativa)

Repositório segue público e aberto (MIT), como estudo e estruturação do processo AI-SDLC. Templates e exemplos passam a usar valores sintéticos (`tenant-example`/`project-demo`, snapshot e caminhos fictícios), casos do Golden Dataset descritos como exemplos sintéticos, `.gitignore` e pasta `examples/` adicionados. Versão inalterada: v3.3.3, catálogo e schemas intactos.

## [3.3.3] - 2026-12-18

### Added
- **Roteamento de Modelos (Helium / Titanium):** **Gemini Helium** (`low`/`medium`/`high`, com `xhigh` sob demanda) como **binding recomendado** dos perfis abstratos `fast-light`/`balanced-workhorse` (worker padrão de alto volume e baixa latência), e **Gemini Titanium** (`high`/`xhigh`) como binding recomendado de `security-adversarial`/`deep-reasoning` em `xhigh` para análises de cibersegurança, risco elevado/LGPD e escalonamentos críticos — no gateway do tenant, sem substituir a abstração agnóstica (D3). Titanium tem acesso restrito (parceiros aprovados): escalonamento só com acesso aprovado; sem acesso, `security-adversarial` abstrato + HITL obrigatório.
- **Contrato de Envelope de Subagente (`1.0.0`):** adicionados `schemas/subagent-envelope.schema.json` e `adapters/subagent_envelope.py` (Pydantic v2 com `extra="forbid"`) para padronizar `idempotency_key`, `run_id`, `trace_id` (= `run_id`), `tenant_id`, `project_id`, `worker`, `scope`, `dlp_status`, `grounding` (`closed_world_only`, `context_snapshot_id`, `evidence_refs`), `eval_status`, `retry_count`, `error_codes` e `payload`. Envelope de nível subagente, complementar aos envelopes canônicos do Orkestra Bot (§4). Grounding estrito como regra: `closed_world_only=true` exige ao menos um `evidence_refs`; `dlp_status.has_secrets=true` ⇒ `blocked` + HITL, sem retry.
- **Política do `Self-Eval Gate`:** padronizados *fan-out*/*fan-in* com *partial retry* (máx. 2 tentativas por subagente), *fallback* cruzado entre famílias de modelos e escalonamento para Titanium (com acesso aprovado; sem acesso, `security-adversarial` abstrato) e/ou HITL em falhas de segurança, *prompt injection* ou vazamento DLP (Doc 4, §4.16; pacote consolidado em `docs/v3.3.3-patch.md`).

### Changed
- **Orkestra OS & Orkestra Bot:** evolução pontual preservando a abstração agnóstica de LLMs e *bots* plugáveis (ex.: Muse, OpenBot, GrokBot, OpenAI, Claude e Gemini), sem acoplamento obrigatório a orquestradores específicos. Catálogo congelado em 13 skills e 42 micro-frameworks, nenhum agente novo.

## 2026-12-16 — v3.3.1 → v3.3.2 (minor compatível)

**O que foi atualizado:**

- Novo Padrão de HU como contrato (Doc 4, §4.15): Mod. 1 padrão (Marcha Standard) e Mod. 2 hardened (Marcha Enterprise Hardened) do Trio de Produto, na skill `sdd-bdd-requirements-forge` e no micro-framework `forge.user_stories`, sem agente ou skill novos.
- Estrutura obrigatória com IDs rastreáveis (`HU-###`, `RN-##` em sintaxe EARS, `CP-##`, `CA-##`, `MSG-##`), critérios de produto por campo em tópicos sem tabelas, critérios de aceite em BDD no Mod. 2, mensagens do sistema catalogadas por tipo, fora de escopo, invariantes e anexos versionados.
- Gates da HU: Definition of Ready com lint determinístico e INVEST, gate duplo com Security Gate quando aplicável (§4.13), Definition of Done com CA convertido em teste executável e FinOps por HU.
- Prompts manuais do Trio Mod. 1 e Mod. 2 no Doc 2, §2.8, prontos para qualquer chat de IA.
- Igualação Drive ↔ Git mantida: mesmo conteúdo no GitHub, no Google Doc e no espelho Markdown do Drive, verificado por leitura de retorno.

**O que não mudou:** catálogo congelado em 13 Skills Especialistas e 42 Micro-Frameworks, schemas preservados, zero breaking change.

## 2026-12-16 — v3.3 → v3.3.1 (minor compatível)

Atualização a partir da documentação completa (Google Doc) revisada em 16/dez/2026.

Igualação Drive ↔ Git (16/dez/2026): esta documentação passa a ser a versão canônica única — completa, mesclada e limpa, sem referências internas — publicada com o mesmo conteúdo no GitHub, no Google Doc e no espelho Markdown do Drive.

**O que foi atualizado:**

- Novo perfil abstrato de capacidade `security-adversarial` em `orkestra.gateway.yaml`, ao lado de `fast-light`, `balanced-workhorse`, `deep-reasoning` e `deep-reasoning-xhigh`, com `reasoning_effort: high | xhigh`, acesso restrito via `allowed_only_for` e fallback determinístico para `deep-reasoning` (Doc 4, §4.13).
- Sub-rotina de Security Gate & Patching no Revisor Crítico (`tech_business_architect`): triagem econômica em `fast-light` + linters determinísticos e verificação adversária sob demanda, com PoC em sandbox, patch cirúrgico com cenário Gherkin/BDD, DLP pré-inferência, HITL com decisor nominal e span OpenTelemetry `review.security_gate` com `trace_id = run_id`.
- Compatibilidade estrita com `SkillRoutingDecision` v3.3: campos obrigatórios inalterados; a resolução para `security-adversarial` acontece na camada de gateway/revisão quando `complexity_tier == "critical"` ou tags de segurança estão ativas.
- Referência à skill `bot-audit` atualizada para o rascunho `0.2.0-draft` (Orkestra Bot v1.2-draft), que continua fora do catálogo.
- A seção de padronização de formato e terminologia (08/dez/2026, sem mudança normativa) foi renumerada de §4.13 para §4.14 para o adendo normativo ocupar o §4.13, como na documentação de origem.

**O que não mudou:** catálogo congelado em 13 Skills Especialistas e 42 Micro-Frameworks (regra M5), schemas v3.3 preservados, zero breaking change, teto `max_budget_usd` padrão de US$ 0,50/run mantido.

## 2026-12-08 — Padronização v3.3 (sem mudança normativa)

Formato Agent Skills, mapeamento OWASP ASI01–ASI10, linguagem de traces e contratos, rótulos pelos 4 pilares de avaliação e pela taxonomia MAST (hoje Doc 4, §4.14).

## 2026-12-04 — Publicação inicial

Documentação Completa v3.3, LICENSE MIT e links cruzados para Orkestra Bot Architecture e Kit PM de IA.
