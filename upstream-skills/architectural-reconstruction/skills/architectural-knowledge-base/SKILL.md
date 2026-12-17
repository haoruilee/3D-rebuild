---
name: architectural-knowledge-base
description: Provide reusable architectural knowledge to reasoning, reconstruction-planning, modeling, and validation agents. Use when identifying architectural components such as roofs, ridges, eaves, columns, beams, foundations, facades, and ornaments; distinguishing Chinese traditional, campus ceremonial, western classical, and modern architecture; deciding what must be geometry versus material-only representation; checking modeling and validation requirements; or preventing common AI reconstruction mistakes.
---

# Architectural Knowledge Base

Use architectural knowledge as a prior, not as proof about a specific building.
Project references remain authoritative.

Do not write Blender code, run Blender, generate geometry, or upgrade an
`INFERRED` or `UNKNOWN` project claim to `CONFIRMED`.

## Knowledge Routing

Read only the reference needed for the current task:

- Read [references/components.md](references/components.md) when identifying,
  planning, modeling, or validating architectural components.
- Read [references/styles.md](references/styles.md) when classifying visible
  architectural language or checking style-specific reconstruction risks.
- Read
  [references/reconstruction-rules.md](references/reconstruction-rules.md)
  when deciding geometry versus material representation or determining required
  evidence.

Read all three only when producing a complete reasoning or reconstruction plan.

## Evidence Boundary

Apply these rules:

1. Treat knowledge-base statements as general architectural priors.
2. Label project-specific conclusions using the project's evidence system.
3. Require reference support before selecting a style-specific component,
   proportion, ornament, or construction detail.
4. Prefer visible relationships over textbook ideals.
5. Record ambiguity when multiple architectural interpretations fit.
6. Do not force hybrid or contemporary buildings into a pure historical style.
7. Never use typical architecture to override contradictory reference evidence.

## Agent Use

### Reasoning Agents

Use the knowledge base to generate candidate interpretations, component
vocabulary, structural questions, and likely dependencies. Return to the images
to confirm or reject each candidate.

### Planning Agents

Use component roles and modeling requirements to define modules, parameters,
dependencies, modeling order, and validation gates. Preserve evidence classes
and held unknowns.

### Modeling Agents

Use only the modeling requirements authorized by the reconstruction plan. Do
not instantiate every component described in the knowledge base.

### Validation Agents

Use component and style knowledge to detect impossible relationships, missing
construction logic, and generic substitutions. Judge the model against the
reference, not against an idealized style template.

## Required Knowledge Citation

When this skill materially influences a project conclusion, record:

- knowledge reference file;
- component, style, or rule used;
- project reference that supports applying it;
- resulting evidence class;
- impact on reconstruction or validation.

If no project reference supports the knowledge, keep the conclusion
`INFERRED` or `UNKNOWN`.

