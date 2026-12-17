# Component Generator Contracts

## Contents

1. Shared Generator Interface
2. Foundation Generator
3. Column Generator
4. Beam Generator
5. Facade Generator
6. Roof Generator
7. Ridge Generator
8. Eave Generator
9. Generator Dependency Rules

## 1. Shared Generator Interface

Every generator must receive:

- component ID and generator type;
- parent module and host anchors;
- coordinate system and units;
- dimensions and allowed ranges;
- confidence source and evidence references;
- representation type;
- material assignment;
- repetition or variant rules;
- editable and locked parameter lists;
- validation tolerances;
- forbidden assumptions.

Every generator must emit:

- stable object or collection names;
- generated component IDs;
- parent-child relationships;
- bounds, count, and principal dimensions;
- parameter bindings;
- material bindings;
- warnings and deviations;
- component-level validation metadata;
- manifest entries.

Every generator must fail when:

- a required dependency is absent;
- a `LOCKED` parameter would be changed;
- a required value is `UNRESOLVED`;
- representation is `HOLD`;
- output would violate a forbidden assumption;
- a blocking plan risk remains open.

## 2. Foundation Generator

### Purpose

Establish the physical datum, footprint, base hierarchy, steps, podiums, and
support contact zones for all dependent systems.

### Required Parameters

- origin and ground elevation;
- footprint width and depth;
- base or plinth height;
- visible slab, podium, stair, and level-change dimensions;
- step count, rise, run, and width when applicable;
- support anchor positions;
- symmetry or asymmetry rules.

### Construction Instructions

1. Create the approved ground and foundation datums.
2. Generate primary footprint volumes.
3. Add visible base layers, steps, ramps, or podium modules in dependency order.
4. Create named support anchors for columns, walls, and structural masses.
5. Preserve visible ground contact and level changes.
6. Omit hidden footings unless the plan explicitly requires them.

### Editable Controls

- footprint dimensions;
- elevation and layer heights;
- step dimensions;
- anchor positions;
- base offsets and visible segmentation.

### Validation

- confirm overall footprint and elevation;
- confirm ground contact;
- confirm anchor count and placement;
- confirm dependent modules remain within allowed bounds;
- confirm no hidden foundation geometry was invented.

## 3. Column Generator

### Purpose

Generate vertical supports, repeated column grids, piers, posts, and approved
base or capital transitions.

### Required Parameters

- section type and dimensions;
- height and vertical datum;
- count, spacing, grid, or explicit positions;
- taper or profile;
- base and capital dimensions;
- host foundation anchors;
- supported beam or roof anchor;
- variant and terminal rules.

### Construction Instructions

1. Resolve foundation anchors and structural grid.
2. Generate the approved shaft or pier profile.
3. Apply height, taper, and section parameters.
4. Add approved base and capital modules as separate controlled layers.
5. Instantiate arrays, mirrors, or explicit variants from one reusable module.
6. Register top and bottom connection anchors.

### Editable Controls

- count and spacing;
- section dimensions;
- height and taper;
- base and capital proportions;
- terminal variants.

### Validation

- confirm count, rhythm, alignment, and section;
- confirm base contact and top support;
- confirm no duplicate terminal columns;
- confirm variations are plan-authorized;
- confirm columns do not float or stop short of supported systems.

## 4. Beam Generator

### Purpose

Generate primary and secondary horizontal members, lintels, visible bearing
layers, and repeated beam systems.

### Required Parameters

- start and end anchors;
- width, depth, and elevation;
- beam class and hierarchy;
- span, repetition, and endpoint rules;
- bearing depth and joint offsets;
- material and host connections.

### Construction Instructions

1. Resolve support anchors.
2. Generate the primary beam volume between approved endpoints.
3. Apply depth, width, elevation, and bearing parameters.
4. Add approved secondary layers or bearing blocks as owned submodules.
5. Reuse beam modules for repeated bays.
6. Register anchors for walls, signs, roof supports, or facade attachments.

### Editable Controls

- span and endpoints;
- section dimensions;
- elevation;
- bearing and end offsets;
- repeated layer spacing.

### Validation

- confirm every beam has support where visible;
- confirm hierarchy and depth;
- confirm endpoints and bearing relationships;
- confirm beams do not pass through unrelated modules;
- confirm decorative bands were not generated as structural beams.

## 5. Facade Generator

### Purpose

Generate facade masses, walls, openings, recesses, projections, panels, and
major visible envelope layers.

### Required Parameters

- facade bounds and host structure;
- wall depth and elevation;
- bay and opening dimensions;
- recess, projection, and panel depth;
- terminal and symmetry rules;
- geometry versus material assignments;
- sign, screen, or cladding attachment anchors.

### Construction Instructions

1. Resolve structural bays and facade datums.
2. Generate primary wall and envelope masses.
3. Cut or construct approved openings.
4. Add identity-relevant recesses, frames, projections, and deep joints.
5. Apply controlled repetition for panels and bays.
6. Assign shallow finish detail to material representation when authorized.
7. Register attachment anchors for decorative systems.

### Editable Controls

- bay widths and opening ratios;
- wall and recess depth;
- projection offsets;
- panel count and spacing;
- terminal variants.

### Validation

- confirm facade proportions and bay count;
- confirm opening position and depth;
- confirm geometry/material decisions;
- confirm facade alignment with structure;
- confirm no flat material substitutes for visible architectural depth.

## 6. Roof Generator

### Purpose

Generate primary roof masses, planes, crowns, visible thickness, intersections,
and roof-host relationships.

### Required Parameters

- roof type and plane topology;
- span, depth, rise, pitch, or profile;
- crown and centerline;
- overhang and thickness;
- hip, valley, corner, and terminal definitions;
- support anchors;
- controlled variants for uncertain geometry.

### Construction Instructions

1. Resolve structural support and roof datums.
2. Generate primary roof planes or approved profile-driven surfaces.
3. establish crown, pitch, rise, span, and overhang.
4. create visible thickness without flattening the roof into a slab.
5. resolve approved hips, valleys, intersections, and terminal conditions.
6. expose ridge and eave attachment paths.
7. preserve uncertain alternatives as tunable variants rather than hidden
   edits.

### Editable Controls

- span, depth, rise, pitch, and crown;
- overhang and thickness;
- corner and terminal offsets;
- plane intersections;
- repeated roof-mass ratios.

### Validation

- confirm silhouette in matched facade and oblique views;
- confirm roof-to-body proportion;
- confirm plane continuity and visible thickness;
- confirm support relationships;
- confirm no dense surface detail masks an incorrect roof mass.

## 7. Ridge Generator

### Purpose

Generate main, hip, and terminal ridge bodies tied to approved roof paths.

### Required Parameters

- ridge path and host roof;
- height, width, thickness, and projection;
- cap layers;
- endpoint and termination type;
- transition rules at hips, crowns, and corners;
- ornament attachment permission.

### Construction Instructions

1. Read the approved ridge path from the roof generator.
2. Generate a continuous ridge body with controlled section.
3. Apply height profile, projection, and cap layers.
4. Resolve endpoints and transitions.
5. Expose ornament anchors only when authorized.

### Editable Controls

- section dimensions;
- height profile;
- cap thickness;
- endpoint offsets;
- transition shape.

### Validation

- confirm ridge continuity and silhouette;
- confirm height and thickness hierarchy;
- confirm endpoints and hip transitions;
- confirm ornaments were not added by default;
- confirm ridge geometry remains attached to its host roof.

## 8. Eave Generator

### Purpose

Generate roof-edge projection, layered thickness, soffit, fascia, drip edge, and
approved repeated edge rhythm.

### Required Parameters

- host roof edge path;
- projection and elevation;
- layer count and thickness;
- soffit and fascia depth;
- corner and terminal transition;
- edge rhythm, tile nose, or rafter-tail representation;
- geometry versus material assignment.

### Construction Instructions

1. Read the approved edge path from the roof generator.
2. Generate primary eave projection and visible thickness.
3. Add approved fascia, soffit, reveal, and drip layers.
4. Resolve corner and terminal transitions.
5. Generate repeated edge rhythm only after the primary eave passes validation.
6. Use material representation for sub-resolution rhythm when authorized.

### Editable Controls

- projection;
- layer thickness and offsets;
- soffit depth;
- edge rhythm count and spacing;
- corner and terminal profiles.

### Validation

- confirm roof-to-eave depth and silhouette;
- confirm edge layering and shadow separation;
- confirm corner continuity;
- confirm no razor-thin slab appearance;
- confirm repeated detail stays within approved density.

## 9. Generator Dependency Rules

Use this dependency order:

```text
foundation
  -> column and facade structural hosts
  -> beam
  -> roof
  -> ridge and eave
  -> facade surface systems
  -> decoration
```

Allow dependencies to branch but not to cycle.

- Foundation owns primary datums and support anchors.
- Columns and walls own beam support anchors.
- Beams and structural walls own roof support anchors.
- Roof owns ridge and eave paths.
- Facade, ridge, and eave own approved decorative attachment anchors.
- A child generator must not rewrite its parent's locked dimensions.

