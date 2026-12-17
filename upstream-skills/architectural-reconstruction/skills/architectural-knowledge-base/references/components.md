# Architectural Components

## Contents

1. Roof
2. Ridge
3. Eave
4. Column
5. Beam
6. Foundation
7. Facade
8. Ornament
9. Cross-Component Rules

Use each component entry as a checklist. Do not assume that a visible building
contains every listed subcomponent.

## 1. Roof

### Visual Identification

- Identify the upper enclosure that sheds weather and completes the silhouette.
- Trace roof planes, pitch, span, crown, overhang, hips, valleys, and visible
  thickness.
- Separate one continuous roof from overlapping or nested roof masses.
- Distinguish a true curved profile from perspective, sag, or decorative edge
  curvature.

### Structural Role

- Transfer dead, wind, rain, and snow loads to walls, beams, frames, or trusses.
- Protect the envelope and control drainage.
- Tie together major building masses and often dominate architectural identity.

### Modeling Requirements

- Model roof mass, plane topology, thickness, overhang, and major transitions
  geometrically.
- Parameterize span, rise, pitch or profile, crown, eave projection, and
  intersections.
- Separate structural roof form from tile, seam, or surface rhythm.
- Preserve roof-to-support relationships and hidden topology as tunable or held
  values when evidence is incomplete.

### Validation Rules

- Compare silhouette before texture.
- Check span, rise, thickness, overhang, crown, corner behavior, and terminal
  conditions in matched views.
- Verify that roof planes meet coherently and that water-shedding logic is
  plausible where visible.
- Confirm that repeated roof masses share intended ratios without accidental
  uniformity.

### Common AI Mistakes

- Replacing a roof with a flat slab plus texture.
- Applying a generic historical roof to a modern hybrid building.
- Exaggerating curvature, corner rise, or ornament.
- Ignoring roof thickness and support depth.
- Using dense tiles to hide an incorrect silhouette.

## 2. Ridge

### Visual Identification

- Identify the high intersection or termination of roof planes.
- Observe main ridges, hip ridges, ridge caps, end terminations, and changes in
  height or thickness.
- Distinguish a structural ridge line from a raised decorative cap.

### Structural Role

- Mark the meeting of sloped roof systems.
- Close and weatherproof the upper roof joint.
- May support or conceal structural members depending on construction.

### Modeling Requirements

- Model a ridge geometrically when it changes silhouette, casts a visible
  shadow, has measurable thickness, or terminates visibly.
- Parameterize height, width, projection, cap layers, endpoints, and
  transitions.
- Keep ridge ornaments separate from the ridge body.

### Validation Rules

- Check height profile, thickness, continuity, projection, and termination.
- Verify relationships between main ridge, hip ridges, roof crown, and corner
  systems.
- Compare ridge visibility at both facade and oblique views.

### Common AI Mistakes

- Treating the ridge as a thin line or texture.
- Making every ridge equally thick.
- Adding palace-style ridge ornaments without evidence.
- Allowing ridge ends to float or intersect roof planes incoherently.

## 3. Eave

### Visual Identification

- Identify the roof edge projecting beyond the wall or support line.
- Observe fascia, drip edge, tile noses, soffit, rafter tails, gutters, edge
  bands, and shadow layers.
- Use shadows to infer depth cautiously.

### Structural Role

- Protect walls and openings from weather.
- Terminate the roof build-up.
- Transfer cantilevered roof-edge loads to the supporting system.

### Modeling Requirements

- Model projection, thickness, layered edge, soffit depth, and corner
  transitions when visible.
- Represent repeated fine edge rhythm efficiently after the main eave geometry
  is correct.
- Anchor eaves to roof planes and support lines.

### Validation Rules

- Check roof-to-eave depth, projection, edge layering, corner continuity, and
  shadow separation.
- Confirm that the eave is not coplanar with the wall or reduced to a flat
  texture when depth is visible.

### Common AI Mistakes

- Modeling a razor-thin roof edge.
- Applying uniform eave projection to unlike roof masses.
- Confusing a gutter or fascia with the entire eave system.
- Adding dense rafter tails unsupported by the image.

## 4. Column

### Visual Identification

- Identify vertical load-bearing or symbolic supports.
- Observe count, spacing, section shape, taper, base, shaft, capital, color, and
  occlusion by walls or panels.
- Distinguish columns from piers, posts, mullions, and decorative pilasters.

### Structural Role

- Transfer roof, beam, floor, or canopy loads to the foundation.
- Establish bays, rhythm, circulation, and facade hierarchy.
- May also serve ceremonial or compositional roles.

### Modeling Requirements

- Model section, height, placement, base, capital, and visible transitions
  geometrically.
- Parameterize grid, count, spacing, taper, and repeated variants.
- Separate structural columns from applied pilasters or decorative sleeves.

### Validation Rules

- Verify count, bay rhythm, alignment, verticality, base contact, and beam
  support.
- Check apparent thickness in matched perspective rather than facade width
  alone.
- Confirm terminal and central columns are not incorrectly duplicated.

### Common AI Mistakes

- Assuming perfect spacing from a distorted image.
- Replacing square piers with round columns because of style expectations.
- Letting columns stop below beams or float above foundations.
- Copying one column type into all structural positions.

## 5. Beam

### Visual Identification

- Identify horizontal or sloped spanning members between supports.
- Observe beam depth, layering, endpoints, lintels, brackets, bearing blocks,
  and shadow lines.
- Distinguish beams from facade trim and signboard borders.

### Structural Role

- Transfer roof, floor, wall, or canopy loads to columns, piers, or walls.
- Stabilize bays and define horizontal construction layers.

### Modeling Requirements

- Model visible depth, span, bearing, and endpoints geometrically.
- Parameterize primary and secondary beam layers separately.
- Attach signs, walls, and roof supports to the correct host layer.
- Preserve beam-column and beam-wall junctions.

### Validation Rules

- Check span, depth, alignment, support contact, endpoints, and hierarchy.
- Verify that beams do not pass unrealistically through columns or terminate
  without support when the joint is visible.

### Common AI Mistakes

- Modeling beams as facade stripes.
- Using the same depth for all horizontal bands.
- Hiding missing support logic behind dark materials.
- Confusing a decorative rail or fascia with a structural beam.

## 6. Foundation

### Visual Identification

- Identify the building-ground interface, plinth, podium, slab, footing
  expression, stairs, ramps, and level changes.
- Observe where columns and walls meet the ground.
- Distinguish a visible base course from an unseen structural footing.

### Structural Role

- Transfer building loads to the ground.
- Establish datum, footprint, level, and moisture separation.

### Modeling Requirements

- Model visible plinths, slabs, podiums, steps, and level changes geometrically.
- Represent hidden footings only when the deliverable requires structural
  completeness and evidence or an explicit inference supports them.
- Parameterize footprint, elevation, step count, riser, tread, and support
  contact.

### Validation Rules

- Check ground contact, elevation, footprint, base thickness, and relationships
  to columns, walls, and stairs.
- Confirm that the model does not float or sink because of a missing datum.

### Common AI Mistakes

- Omitting the base because it is partially occluded.
- Inventing deep footings for a visual collectible.
- Treating paving lines as foundation geometry.
- Changing foundation width to fix unrelated facade proportions.

## 7. Facade

### Visual Identification

- Identify the exterior composition of walls, openings, bays, panels, piers,
  screens, glazing, signs, and surface layers.
- Read facade hierarchy from large masses to openings to surface segmentation.
- Distinguish applied cladding from structural depth.

### Structural Role

- Enclose, protect, ventilate, illuminate, and communicate building identity.
- May be load-bearing, framed infill, curtain wall, screen, or symbolic front.

### Modeling Requirements

- Model mass changes, openings, recesses, projections, deep joints, and
  identity-critical frames geometrically.
- Use materials or normal detail for shallow color, finish, and fine texture
  when silhouette and parallax are unaffected.
- Parameterize bay rhythm, opening ratios, wall depth, panel divisions, and
  major alignments.

### Validation Rules

- Compare facade width-height ratios, bay counts, openings, depth hierarchy,
  alignments, and terminal conditions.
- Verify that material boundaries do not substitute for visible recesses or
  projections.

### Common AI Mistakes

- Reconstructing a facade as a flat image plane.
- Turning every visible seam into geometry.
- Averaging irregular bays into perfect symmetry.
- Adding generic windows or doors not shown in references.

## 8. Ornament

### Visual Identification

- Identify non-primary elements with symbolic, decorative, textual, or
  recognition value.
- Observe placement, count, repetition, scale, attachment, depth, and relation
  to host components.
- Distinguish ornament from structural brackets, weathering, shadows, and image
  artifacts.

### Structural Role

- Communicate identity, hierarchy, institution, culture, or craftsmanship.
- May also terminate, protect, or articulate a structural component.

### Modeling Requirements

- Model ornament geometrically when it affects silhouette, casts meaningful
  shadows, requires relief, or remains identity-critical at output scale.
- Use material representation for shallow painted or printed motifs without
  parallax.
- Attach every ornament to an approved host module.

### Validation Rules

- Check evidence, count, placement, orientation, size, attachment, and
  visibility at the intended viewing or print scale.
- Confirm that ornament does not alter locked proportions.

### Common AI Mistakes

- Adding style-typical decoration without reference evidence.
- Overscaling ornament to make it visible.
- Modeling lighting artifacts or compression noise.
- Using decoration to compensate for weak massing or structure.

## 9. Cross-Component Rules

- Establish foundation and silhouette before structure.
- Establish structure before joints.
- Establish joints before surface detail and ornament.
- Preserve host relationships: foundation supports structure, structure
  supports roof, and components host surface and decorative systems.
- Use the least complex representation that preserves silhouette, parallax,
  shadow, identity, and manufacturing intent.
- Validate each component in relation to adjacent systems, not in isolation.

