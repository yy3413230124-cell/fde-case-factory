"""Pydantic v2 contracts for the V1.0 case workspace."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

CaseType = Literal["product", "technical", "business", "system", "agent", "comprehensive"]
FactStatus = Literal["verified", "partially_verified", "inferred", "unverified", "contradicted"]
VisualType = Literal["product-ui", "business-flow", "architecture", "technical", "data-chart", "editorial"]
StageName = Literal["intake", "editorial", "visual_planning", "production", "publishing", "quality"]


class ContractModel(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)


class CaseDetails(ContractModel):
    id: str = Field(min_length=2, max_length=63, pattern=r'^[a-z0-9][a-z0-9-]+$')
    title: str = Field(min_length=1)
    type: CaseType
    language: str = 'zh-CN'
    primary_angle: str = Field(min_length=1)
    audience: list[str] = Field(default_factory=list)
    reader_promise: str = ''
    key_points: list[str] = Field(default_factory=list)
    learning_outcomes: list[str] = Field(default_factory=list)


class WritingConfig(ContractModel):
    profile: str = 'project-driven-structured-technical'
    technical_density: Literal['low', 'medium', 'high'] = 'high'
    scan_friendly: bool = True


class VisualConfig(ContractModel):
    art_direction: str = ''
    image_generation: Literal['disabled'] = 'disabled'


class ImplementationScope(ContractModel):
    name: str = Field(min_length=1)
    level: Literal['A', 'B', 'C', 'D', 'E', 'none']


class ImplementationConfig(ContractModel):
    scopes: list[ImplementationScope] = Field(default_factory=list)


class PublishingConfig(ContractModel):
    markdown: Literal['required', 'optional'] = 'required'
    html: Literal['required', 'optional'] = 'required'
    pdf: Literal['required', 'optional'] = 'required'
    social_assets: Literal['required', 'optional'] = 'optional'


class CaseFile(ContractModel):
    schema_version: Literal[1]
    case: CaseDetails
    writing: WritingConfig = Field(default_factory=WritingConfig)
    visual: VisualConfig = Field(default_factory=VisualConfig)
    implementation: ImplementationConfig = Field(default_factory=ImplementationConfig)
    publishing: PublishingConfig = Field(default_factory=PublishingConfig)


class EvidenceSource(ContractModel):
    id: str = Field(min_length=1)
    path: str = Field(min_length=1)
    type: str = Field(min_length=1)
    hash: str | None = Field(
        default=None,
        pattern=r'^[a-f0-9]{64}


class EvidenceClaim(ContractModel):
    id: str = Field(min_length=1)
    statement: str = Field(min_length=1)
    sources: list[str]
    status: FactStatus


class EvidenceFile(ContractModel):
    schema_version: Literal[1]
    sources: list[EvidenceSource]
    claims: list[EvidenceClaim]

    @model_validator(mode='after')
    def unique_ids(self) -> EvidenceFile:
        source_ids = [item.id for item in self.sources]
        claim_ids = [item.id for item in self.claims]
        if len(source_ids) != len(set(source_ids)):
            raise ValueError('evidence source IDs must be unique')
        if len(claim_ids) != len(set(claim_ids)):
            raise ValueError('evidence claim IDs must be unique')
        known_sources = set(source_ids)
        for claim in self.claims:
            missing = set(claim.sources) - known_sources
            if missing:
                raise ValueError(f'claim {claim.id} references unknown sources: {sorted(missing)}')
        return self


class VisualItem(ContractModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    section: str = Field(min_length=1)
    type: VisualType
    purpose: str = Field(min_length=1)
    source_claims: list[str]
    skill_route: list[str]
    tool: str = Field(min_length=1)
    outputs: list[str] = Field(min_length=1)
    acceptance: list[str] = Field(min_length=1)


class VisualPlanFile(ContractModel):
    schema_version: Literal[1]
    visuals: list[VisualItem]

    @model_validator(mode='after')
    def unique_visual_ids(self) -> VisualPlanFile:
        ids = [item.id for item in self.visuals]
        if len(ids) != len(set(ids)):
            raise ValueError('visual IDs must be unique')
        return self


class StageState(ContractModel):
    intake: str
    editorial: str
    visual_planning: str
    production: str
    publishing: str
    quality: str


class Checkpoint(ContractModel):
    artifact: str = Field(min_length=1)
    revision: int = Field(ge=1)


class RunStateFile(ContractModel):
    schema_version: Literal[1]
    case_id: str = Field(min_length=2)
    current_stage: StageName
    stages: StageState
    last_checkpoint: Checkpoint | None = None
    next_action: list[str]
    blocked: bool


class HostAvailability(ContractModel):
    installation: Literal['unknown', 'installed', 'not_installed']
    tool_connection: Literal['unknown', 'connected', 'not_connected']


class SkillRecord(ContractModel):
    id: str = Field(min_length=1)
    purpose: str = Field(min_length=1)
    task_types: list[str] = Field(min_length=1)
    runtime: Literal['project_bundled', 'external']
    hosts: dict[str, HostAvailability] = Field(default_factory=dict)
    prerequisites: list[str] = Field(default_factory=list)
    outputs: list[str] = Field(default_factory=list)


class SkillRegistryFile(ContractModel):
    schema_version: Literal[1]
    skills: list[SkillRecord]

    @model_validator(mode='after')
    def unique_skill_ids(self) -> SkillRegistryFile:
        ids = [item.id for item in self.skills]
        if len(ids) != len(set(ids)):
            raise ValueError('skill IDs must be unique')
        return self


def load_yaml_model(path: Path, model_type: type[ContractModel]) -> ContractModel:
    try:
        with path.open('r', encoding='utf-8') as stream:
            payload = yaml.safe_load(stream)
    except (OSError, yaml.YAMLError) as error:
        raise ValueError(f'cannot read {path.name}: {error}') from error
    if not isinstance(payload, dict):
        raise TypeError(f'{path.name} must contain a YAML mapping')
    try:
        return model_type.model_validate(payload)
    except Exception as error:
        raise ValueError(f'{path.name} validation failed: {error}') from error,
    )


class EvidenceClaim(ContractModel):
    id: str = Field(min_length=1)
    statement: str = Field(min_length=1)
    sources: list[str]
    status: FactStatus


class EvidenceFile(ContractModel):
    schema_version: Literal[1]
    sources: list[EvidenceSource]
    claims: list[EvidenceClaim]

    @model_validator(mode='after')
    def unique_ids(self) -> EvidenceFile:
        source_ids = [item.id for item in self.sources]
        claim_ids = [item.id for item in self.claims]
        if len(source_ids) != len(set(source_ids)):
            raise ValueError('evidence source IDs must be unique')
        if len(claim_ids) != len(set(claim_ids)):
            raise ValueError('evidence claim IDs must be unique')
        known_sources = set(source_ids)
        for claim in self.claims:
            missing = set(claim.sources) - known_sources
            if missing:
                raise ValueError(f'claim {claim.id} references unknown sources: {sorted(missing)}')
        return self


class VisualItem(ContractModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    section: str = Field(min_length=1)
    type: VisualType
    purpose: str = Field(min_length=1)
    source_claims: list[str]
    skill_route: list[str]
    tool: str = Field(min_length=1)
    outputs: list[str] = Field(min_length=1)
    acceptance: list[str] = Field(min_length=1)


class VisualPlanFile(ContractModel):
    schema_version: Literal[1]
    visuals: list[VisualItem]

    @model_validator(mode='after')
    def unique_visual_ids(self) -> VisualPlanFile:
        ids = [item.id for item in self.visuals]
        if len(ids) != len(set(ids)):
            raise ValueError('visual IDs must be unique')
        return self


class StageState(ContractModel):
    intake: str
    editorial: str
    visual_planning: str
    production: str
    publishing: str
    quality: str


class Checkpoint(ContractModel):
    artifact: str = Field(min_length=1)
    revision: int = Field(ge=1)


class RunStateFile(ContractModel):
    schema_version: Literal[1]
    case_id: str = Field(min_length=2)
    current_stage: StageName
    stages: StageState
    last_checkpoint: Checkpoint | None = None
    next_action: list[str]
    blocked: bool


class HostAvailability(ContractModel):
    installation: Literal['unknown', 'installed', 'not_installed']
    tool_connection: Literal['unknown', 'connected', 'not_connected']


class SkillRecord(ContractModel):
    id: str = Field(min_length=1)
    purpose: str = Field(min_length=1)
    task_types: list[str] = Field(min_length=1)
    runtime: Literal['project_bundled', 'external']
    hosts: dict[str, HostAvailability] = Field(default_factory=dict)
    prerequisites: list[str] = Field(default_factory=list)
    outputs: list[str] = Field(default_factory=list)


class SkillRegistryFile(ContractModel):
    schema_version: Literal[1]
    skills: list[SkillRecord]

    @model_validator(mode='after')
    def unique_skill_ids(self) -> SkillRegistryFile:
        ids = [item.id for item in self.skills]
        if len(ids) != len(set(ids)):
            raise ValueError('skill IDs must be unique')
        return self


def load_yaml_model(path: Path, model_type: type[ContractModel]) -> ContractModel:
    try:
        with path.open('r', encoding='utf-8') as stream:
            payload = yaml.safe_load(stream)
    except (OSError, yaml.YAMLError) as error:
        raise ValueError(f'cannot read {path.name}: {error}') from error
    if not isinstance(payload, dict):
        raise TypeError(f'{path.name} must contain a YAML mapping')
    try:
        return model_type.model_validate(payload)
    except Exception as error:
        raise ValueError(f'{path.name} validation failed: {error}') from error