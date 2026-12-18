"""Adapter Pydantic v2 do envelope de subagente do Orkestra (v1.0.0).

Envelope de nível subagente, complementar aos envelopes canônicos de
entrada/saída do Orkestra Bot (§4) — não os substitui.
Regras impostas aqui além do JSON Schema:
- trace_id == run_id (run pai, regra vigente M2/C5);
- closed_world_only=True exige ao menos um item em evidence_refs;
- dlp_status.has_secrets=True exige eval_status="blocked" (sem retry, HITL).
"""
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class WorkerConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    adapter: Literal["orkestra-native", "gemini", "openai", "claude", "muse", "openbot", "grokbot", "custom"]
    # Binding recomendado dos perfis abstratos: fast-light/balanced-workhorse
    # -> helium; security-adversarial/deep-reasoning xhigh -> titanium
    # (Titanium só com acesso aprovado; sem acesso, security-adversarial
    # abstrato + HITL obrigatório).
    model_profile: Literal["helium", "titanium", "fallback-light", "fallback-reasoning", "cross-family-eval"]
    thinking_level: Literal["low", "medium", "high", "xhigh"]


class ScopeConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    task_type: Literal["intake_triage", "user_stories", "bdd_gherkin", "evals_mocks", "code_diff", "security_review"]
    risk_tier: Literal["low", "medium", "high", "critical"]
    allowed_tools: list[str] = Field(default_factory=list)


class DlpStatus(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sanitized: bool
    has_pii: bool
    has_secrets: bool
    redactions: int = Field(ge=0)


class GroundingInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")
    closed_world_only: bool = True
    context_snapshot_id: str = Field(min_length=4)
    evidence_refs: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _evidence_required_when_closed_world(self) -> "GroundingInfo":
        if self.closed_world_only and not self.evidence_refs:
            raise ValueError(
                "closed_world_only=True exige ao menos um item em evidence_refs"
            )
        return self


class SubagentEnvelope(BaseModel):
    model_config = ConfigDict(extra="forbid")
    envelope_version: Literal["1.0.0"] = "1.0.0"
    idempotency_key: str = Field(min_length=16, max_length=128)
    run_id: str = Field(min_length=8)
    trace_id: str = Field(min_length=8)
    tenant_id: str = Field(min_length=2)
    project_id: str = Field(min_length=2)
    worker: WorkerConfig
    scope: ScopeConfig
    dlp_status: DlpStatus
    grounding: GroundingInfo
    eval_status: Literal["pending", "pass", "retry_required", "escalated_titanium", "escalated_hitl", "blocked"]
    retry_count: int = Field(ge=0, le=2, default=0)
    error_codes: list[
        Literal[
            "SCHEMA_INVALID",
            "GROUNDING_MISSING",
            "CONFLICT_CROSS_ARTIFACT",
            "PROMPT_INJECTION_DETECTED",
            "DLP_SECRET_LEAK",
            "SECURITY_RISK_HIGH",
            "TOKEN_TIMEOUT",
            "PROVIDER_ERROR",
        ]
    ] = Field(default_factory=list)
    payload: dict[str, Any]

    @model_validator(mode="after")
    def _cross_field_rules(self) -> "SubagentEnvelope":
        if self.trace_id != self.run_id:
            raise ValueError("trace_id deve ser igual a run_id (run pai)")
        if self.dlp_status.has_secrets and self.eval_status != "blocked":
            raise ValueError(
                "dlp_status.has_secrets=True exige eval_status='blocked' "
                "(sem retry, escalonamento HITL obrigatório)"
            )
        return self
