# Reconstruction Representation Rules

## Contents

1. Decision Principles
2. Must Be Modeled Geometrically
3. Can Be Material Only
4. Requires Reference Evidence
5. Geometry Versus Material Decision Test
6. Scale and Deliverable Rules
7. Validation Rules
8. Common AI Failure Patterns

## 1. Decision Principles

Choose representation according to:

- silhouette impact;
- parallax and depth;
- shadow and occlusion;
- architectural role;
- identity importance;
- reference resolution;
- intended camera distance;
- print or manufacturing scale;
- performance budget.

Use geometry only when geometry communicates necessary form. Use material-only
representation only when depth is unnecessary. Use no representation when
evidence is insufficient and the feature is not safely inferable.

## 2. Must Be Modeled Geometrically

Model a feature geometrically when one or more conditions apply:

- it changes the primary or secondary silhouette;
- it creates visible parallax across approved views;
- it casts or receives identity-relevant shadows;
- it forms a structural or spatial boundary;
- it creates an opening, recess, projection, overlap, or termination;
- it defines a load-path or visible construction relationship;
- it remains a raised, recessed, or separate feature at target output scale;
- it must exist physically in a printed result.

Typical geometry candidates:

- foundation, podium, stairs, and ground-level changes;
- primary masses, walls, openings, columns, beams, and deep facade layers;
- roof planes, crown, ridges, eaves, hips, valleys, and visible thickness;
- deep cornices, canopies, balconies, screens, and frames;
- architectural joints and terminal conditions;
- large signs, reliefs, and ornaments that affect silhouette or shadow;
- printed lettering and small assets when reproducible at target scale.

Geometry must still have project-specific evidence or approved inference.

## 3. Can Be Material Only

Use material, color, roughness, normal, bump, displacement, or texture
representation when all relevant conditions hold:

- the feature does not affect silhouette at approved views;
- parallax and cast shadow are negligible;
- depth is below reference resolution or output significance;
- the feature is a finish, stain, paint, print, weathering, or shallow pattern;
- the intended deliverable supports material rendering;
- no physical relief is required for printing.

Typical material-only candidates:

- paint color and broad finish variation;
- fine stone, concrete, wood, or plaster texture;
- shallow mortar, tile, or panel rhythm at distant views;
- stains, weathering, dirt, and surface aging;
- printed graphics without relief;
- glazing tint and controlled reflectance;
- micro-scratches and sub-resolution ornament.

Do not use a material to fake visible mass, wall depth, roof thickness, deep
joints, or silhouette.

## 4. Requires Reference Evidence

Require direct project evidence before adding:

- identity-critical component count, placement, or text;
- building names, institutional lettering, logos, dates, and emblems;
- roof type, ridge ornament, corner rise, bracket systems, statues, lanterns,
  balustrades, and symbolic objects;
- historical rank, religious, civic, or institutional iconography;
- non-visible rear, roof, courtyard, or interior geometry presented as final;
- exact material, color, finish, or pattern when color references are
  unreliable;
- irregular asymmetry, damage, repairs, additions, and site-specific objects;
- small decorative systems that could change style classification;
- hidden structural detail not required by the visible deliverable.

General knowledge can suggest questions and alternatives. It cannot confirm
that these features exist on the target building.

## 5. Geometry Versus Material Decision Test

For each feature, answer in order:

1. Is the feature visible in a project reference?
   - If no, keep it `UNKNOWN` unless an explicit bounded inference is approved.
2. Does it affect silhouette?
   - If yes, use geometry.
3. Does it create visible depth, parallax, occlusion, or cast shadow?
   - If yes, use geometry.
4. Does it define structure, an opening, a joint, or an attachment?
   - If yes, use geometry.
5. Must it survive physical printing?
   - If yes, use printable geometry or omit it explicitly.
6. Is it a shallow finish visible only through color or reflectance?
   - If yes, material-only may be sufficient.
7. Is it below reference or output resolution?
   - If yes, simplify, use material, or omit.
8. Would representation change architectural identity?
   - If yes, require stronger reference evidence and validation.

Record the decision:

| Feature | Representation | Evidence | Scale basis | Validation |
|---|---|---|---|---|

Allowed representation values:

- `GEOMETRY`
- `MATERIAL`
- `HYBRID`
- `OMIT`
- `HOLD`

## 6. Scale and Deliverable Rules

### Visual Collectible

- Preserve silhouette, depth hierarchy, characteristic joints, and recognition
  details.
- Simplify sub-resolution repetition without flattening architectural form.
- Use material detail where physical relief is not required.

### Real-Time or Interactive

- Preserve dominant geometry and bake or materialize secondary surface detail.
- Control object and triangle counts by system, not by deleting identity-critical
  geometry.

### FDM Print

- Convert required visible relief and attached detail into printable geometry.
- Relate dimensions to nozzle width, layer height, orientation, support, and
  strength.
- Omit or thicken sub-resolution features only in a print derivative.

### Resin Print

- Relate detail to XY resolution, layer height, resin behavior, orientation, and
  support damage.
- Model relief and small assets only when printable and cleanable.

Never modify the visual source master to solve manufacturing constraints.

## 7. Validation Rules

- Validate geometry decisions in matched facade and oblique views.
- Validate material-only decisions at intended render distance and lighting.
- Check that no material-only feature should cast a structural shadow.
- Check that geometry does not invent detail beyond reference resolution.
- Compare silhouette and structure before surface detail.
- Verify every identity-critical feature against a reference identifier.
- Record accepted simplifications and their target scale.
- Treat unsupported additions as blocking when they change style or identity.

## 8. Common AI Failure Patterns

- Modeling every image edge as geometry.
- Using texture to fake roof, eave, opening, or wall depth.
- Generating dense detail before silhouette approval.
- Adding style-typical ornament without evidence.
- Treating shadows, reflections, foliage, or compression artifacts as
  components.
- Copying hidden geometry from unrelated buildings.
- Converting an uncertain estimate into a locked dimension.
- Assuming more detail always improves fidelity.
- Letting print constraints overwrite the editable visual master.
- Using materials to hide wrong proportions or missing structure.

