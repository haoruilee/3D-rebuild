---
name: printing-preparation
description: Prepare an approved architectural collectible model for FDM or resin manufacturing while preserving the visual source master. Use when planning STL derivation, checking wall and relief dimensions, selecting print-specific tolerances, repairing manifold geometry, validating exports, or documenting slicer-oriented print rules.
---

# Printing Preparation

Create a print-specific derivative from an accepted visual master. Never treat
the manufacturing mesh as the editable architectural source.

## Preconditions

- Require visual acceptance or an explicit decision to print a known revision.
- Record target process, printer class, nozzle or pixel size, material, scale,
  orientation, and assembly strategy.
- Preserve the visual master unchanged.

## Shared Workflow

1. Duplicate the accepted model into a named print-only derivative.
2. Establish final physical scale and minimum reproducible feature sizes.
3. Review thin walls, unsupported spans, floating parts, trapped volumes,
   fragile projections, relief depth, and contact areas.
4. Choose monolithic, keyed, or multi-part construction based on manufacturing
   needs.
5. Apply repair only to the print derivative.
6. Export STL or another requested manufacturing format with explicit units.
7. Re-import and validate the exported file independently.

## FDM Rules

- Relate wall and detail dimensions to nozzle width and layer height.
- Check bridging, overhangs, bed contact, support access, and anisotropic
  strength.
- Thicken small text, railings, eaves, cords, and ornamental projections only
  when the requested scale requires it.
- Avoid dense surface geometry that cannot be resolved by the selected nozzle.

## Resin Rules

- Relate feature size to XY resolution, layer height, resin behavior, and
  post-processing.
- Check suction cups, hollowing, drain and vent paths, support scars, and brittle
  projections.
- Orient important facades and text to limit support damage.
- Avoid sealed cavities and uncured resin traps.

## STL Validation

Report:

- object and shell count;
- boundary and non-manifold edges;
- degenerate or zero-area faces;
- inverted normals and self-intersection risks;
- dimensions, units, triangle count, and file hash;
- whether project and delivery copies match.

## Output Contract

Produce:

- a print-preparation manifest;
- a process-specific risk report;
- a validated manufacturing derivative when export is authorized;
- slicer assumptions and recommended orientation;
- a clear statement that the visual master remained unchanged.

Do not change architectural proportions or invent geometry to solve a printing
problem without explicit approval.

