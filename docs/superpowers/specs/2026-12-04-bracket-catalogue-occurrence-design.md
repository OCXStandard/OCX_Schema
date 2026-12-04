# Bracket catalogue occurrence (Mode 2) — design

Date: 2026-12-04
Schema: `ocx/OCX_Schema.xsd` (3.3.0, `working_draft`)

## Goal

Support the intended `BracketCatalogue` scheme: the catalogue holds the invariant
bracket parameters and nominal shape; a bracket instance references a catalogue
entry, is placed by a `Transformation`, and carries the data the catalogue cannot
hold — the final (trimmed) contour and the references to the connected objects
(supports) on each bracket side.

## Current state (3.3.0)

`Bracket_T` Mode 2 has `CatalogueBracketRef`, `Transformation`, `PlateMaterial`,
`Offset?`, `UnboundedGeometry?`, `BracketTopology?`, `CutBy?`, `InnerContour*`,
`StiffenedBy?`.

Gaps:

1. No `OuterContour`: the final contour of the occurrence cannot be expressed.
2. `BracketTopology` is optional and still allows the deprecated `LimitedBy`, so
   the supports are not guaranteed and may be unordered.

## Design

### 1. New group `BracketSupports`

Extract the ordered sequence from `BracketTopology` into a named group:

```xml
<xs:group name="BracketSupports">
  <xs:sequence>
    <xs:element ref="ocx:Support1Limit"/>
    <xs:element ref="ocx:Support2Limit"/>
    <xs:element ref="ocx:Support3Limit"/>
    <xs:element ref="ocx:Support4Limit" minOccurs="0"/>
    <xs:element ref="ocx:Support5Limit" minOccurs="0"/>
  </xs:sequence>
</xs:group>
```

The corner/side numbering documentation moves to `BracketSupports`;
`BracketTopology` refers to it.

`BracketTopology` becomes `choice(LimitedBy | group ref BracketSupports)`.
Mode 1 is unchanged in content model.

### 2. `Bracket_T` Mode 2

New sequence:

1. `CatalogueBracketRef` (required)
2. `Transformation` (required)
3. `PlateMaterial` (required)
4. `Offset` (optional)
5. `OuterContour` (required, new) — the final, trimmed bracket contour in 3D
   model space, as in Mode 1. It lies in the bracket plane defined by the
   `Transformation` (Origin, PrimaryAxis, SecondaryAxis).
6. `BracketSupports` (required, replaces optional `BracketTopology`) — ordered
   sides S1..Sn, n = 3..5; legacy `LimitedBy` is not allowed in Mode 2.
7. `CutBy` (optional)
8. `InnerContour` (0..n)
9. `StiffenedBy` (optional)

`UnboundedGeometry` is removed from Mode 2. A catalogue bracket is planar: its
(web) surface is the plane through the `Transformation` Origin with normal
PrimaryAxis x SecondaryAxis, and `OuterContour` bounds that plane.

Mode 2 documentation is updated to state the split of responsibility: catalogue
= parameters + nominal 2D contour; occurrence = placement, final 3D contour,
supports, material and instance features.

### 2a. Choice between Mode 1 and Mode 2

The existing `Bracket_T` choice is kept. Mode 2 is for planar, unflanged,
parametric brackets from the catalogue. Brackets that cannot be expressed this
way — flanged brackets (`FlangeEdgeReinforcement`, or an `EdgeReinforcement`
object), non-planar or otherwise non-standard brackets — are directly
instantiated with Mode 1 (inline definition, with optional `UnboundedGeometry`).
The `Bracket_T` documentation states this.

### 3. Catalogue parameters without flange

New type `CatalogueBracketParameters_T` holding the current `BracketParameters_T`
content **except** `FlangeEdgeReinforcement`: `ArmLengthU`, `ArmLengthV`,
`UDirection`, `VDirection`, `Origin`, `Unose?`, `Vnose?`, `FreeEdgeRadius?`,
`choice(FeatureCope | BracketCope{1..5})?`.

`BracketParameters_T` becomes an extension of `CatalogueBracketParameters_T`
adding `FlangeEdgeReinforcement` (optional). Since `FlangeEdgeReinforcement` is
the last element today, the Mode 1 content model and element order are
unchanged.

New global element `CatalogueBracketParameters` of type
`CatalogueBracketParameters_T`, with the same `BracketCope/@corner` unique
constraint as `BracketParameters`. `CatalogueBracket_T` uses
`CatalogueBracketParameters` instead of `BracketParameters`, so a flange in a
catalogue entry fails schema validation.

Documentation of `CatalogueBracket_T` states that, in catalogue space,
`UDirection` = (1, 0, 0), `VDirection` = (0, 1, 0) and `Origin` = (0, 0, 0) by
convention; placement in the model is given solely by the occurrence's
`Transformation`. It also states that catalogue brackets are planar and
unflanged.

### 4. Changelog

Add entries to `CHANGELOG.md` / `PRERELEASE_CHANGELOG.md` under 3.3.0
describing the Mode 2 changes, the new `BracketSupports` group and the new
`CatalogueBracketParameters` element/type. Regenerate
databindings only if the repository release process requires it for this change.

## Compatibility

Mode 2 and `SupportNLimit` are new in 3.3.0 (unreleased); no impact on 3.2.0
models. Mode 1 content is unchanged.

## Testing

Compile the schema offline with `xmlschema` (UnitsML mapped to
`ocx/unitsmlSchema_lite-0.9.18.xsd`) and validate small instance documents:

- valid: Mode 2 bracket with `OuterContour` and 3 `SupportNLimit` elements;
- invalid: Mode 2 without `OuterContour`;
- invalid: Mode 2 using `LimitedBy`;
- invalid: Mode 2 with fewer than 3 supports;
- invalid: Mode 2 with `UnboundedGeometry`;
- invalid: `CatalogueBracket` with `FlangeEdgeReinforcement`;
- valid: Mode 1 bracket with `FlangeEdgeReinforcement` (regression);
- valid: existing Mode 1 bracket with `LimitedBy` (regression).
