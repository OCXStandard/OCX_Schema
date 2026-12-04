# Bracket Catalogue Occurrence (Mode 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make a catalogue bracket occurrence (Bracket Mode 2) carry its final 3D `OuterContour` and mandatory ordered supports, and restrict catalogue entries to planar, unreinforced brackets.

**Architecture:** All schema changes are in `ocx/OCX_Schema.xsd` (XSD 1.0). The ordered support sequence moves into a reusable group, `BracketSupports`. Mode 2 of `Bracket_T` gets a required `OuterContour` and a required `BracketSupports`, and loses `UnboundedGeometry`. A new base type, `CatalogueBracketParameters_T`, holds the bracket parameters without edge reinforcement; `BracketParameters_T` extends it, so Mode 1 is unchanged. Schema behaviour is checked by a new pytest module that validates small standalone XML fragments with `xmlschema`.

**Tech Stack:** XSD 1.0, Python, pytest, xmlschema, run via `uv` (no manifest changes).

**Spec:** `docs/superpowers/specs/2026-12-04-bracket-catalogue-occurrence-design.md`

---

## Background for the implementer

- The OCX schema namespace is `https://3docx.org/fileadmin//ocx_schema//V330//OCX_Schema.xsd` (prefix `ocx`). `elementFormDefault="qualified"`, `attributeFormDefault="unqualified"`: global attributes referenced via `ref=` (for example `ocx:GUIDRef`, `ocx:refType`, `ocx:hasEdgeReinforcement`) are written **prefixed** in instances; locally declared attributes (`id`, `localRef`, `unit`, `corner`, `numericvalue`) are unprefixed.
- `OCX_Schema.xsd` imports UnitsML from the web. Always compile offline by mapping the UnitsML namespace to the local file with an **absolute** path (a relative path resolves against `ocx/` and fails).
- The repository has no test suite yet. Tests are run with
  `uv run --no-project --with pytest --with xmlschema pytest tests -q`
  so that no dependency manifest is changed.
- Test fixtures are standalone fragments rooted at a global element (`ocx:Bracket`, `ocx:CatalogueBracket`). Every IDREF (`localRef`, `unit`) points at the root `id="b1"` so that it resolves without a full model.
- Line numbers drift; locate edit targets by the quoted text, not by line number.
- Commit messages end with the trailer
  `Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`.

## File structure

- Create `tests/test_bracket_schema.py`: the fixture builders and all bracket schema tests.
- Modify `ocx/OCX_Schema.xsd`:
  - group `BracketTopology` and new group `BracketSupports`;
  - `Bracket_T` Mode 1/Mode 2;
  - `BracketParameters_T`, plus the new `CatalogueBracketParameters_T` and element `CatalogueBracketParameters`;
  - `CatalogueBracket_T` and the `CatalogueBracket` documentation;
  - the `BracketCope_T` documentation cross-reference.
- Modify `CHANGELOG.md`: the `[Unreleased] - 3.3.0` / `### Changed` section.

---

### Task 0: Feature branch

- [ ] **Step 1: Create the branch from the commit holding the spec and this plan**

Run:
```powershell
git switch -c feat/bracket_catalogue_occurrence
git --no-pager log --oneline -1
```
Expected: the latest commit adds this plan (`docs: plan ...`).

---

### Task 1: Test harness and Mode 1 regression tests

**Files:**
- Create: `tests/test_bracket_schema.py`

- [ ] **Step 1: Create the test module with the fixtures and the Mode 1 regression test**

`tests/test_bracket_schema.py`:
```python
"""Schema tests for bracket Mode 1, Mode 2 (catalogue occurrence) and the bracket catalogue.

Fixtures are standalone XML fragments rooted at ocx:Bracket or ocx:CatalogueBracket.
All IDREF attributes (localRef, unit) point at the root id "b1" so they resolve
without a full OCX model.
"""
import os
from pathlib import Path

import pytest
import xmlschema

ROOT = Path(__file__).resolve().parents[1]
OCX_NS = "https://3docx.org/fileadmin//ocx_schema//V330//OCX_Schema.xsd"
UNITSML_NS = "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
GUID = "123e4567-e89b-12d3-a456-426614174000"


def q(value):
    return f'numericvalue="{value}" unit="b1"'


def point(coordinates):
    return f'<ocx:Point3D coordinates="{coordinates}" unit="b1"/>'


def free_edge(i):
    return (
        f'<ocx:FreeEdgeCurve3D id="fe{i}"><ocx:CurveLength {q(1)}/>'
        f'<ocx:Line3D id="l{i}"><ocx:CurveLength {q(1)}/>'
        '<ocx:StartPoint coordinates="0 0 0" unit="b1"/>'
        '<ocx:EndPoint coordinates="1 0 0" unit="b1"/>'
        "</ocx:Line3D></ocx:FreeEdgeCurve3D>"
    )


def supports(n):
    return "".join(
        f"<ocx:Support{i}Limit>{free_edge(i)}</ocx:Support{i}Limit>" for i in range(1, n + 1)
    )


def cope(corner):
    return f'<ocx:BracketCope corner="{corner}"><ocx:CopeRadius {q(0.05)}/></ocx:BracketCope>'


MASS = (
    f"<ocx:MassProperties><ocx:MouldedDryWeight {q(1)}/>"
    '<ocx:MouldedCenterOfGravity coordinates="0 0 0" unit="b1"/></ocx:MassProperties>'
)
OUTER_CONTOUR = (
    '<ocx:OuterContour><ocx:PolyLine3D id="pl1" isClosed="true">'
    f'<ocx:CurveLength {q(1)}/>{point("0 0 0")}{point("1 0 0")}{point("0 1 0")}{point("0 0 0")}'
    "</ocx:PolyLine3D></ocx:OuterContour>"
)
LIMITED_BY = f"<ocx:LimitedBy>{free_edge(9)}</ocx:LimitedBy>"
UNBOUNDED = (
    "<ocx:UnboundedGeometry>"
    f'<ocx:UnboundedSurfaceRef localRef="b1" ocx:refType="ocx:Surface" ocx:GUIDRef="{GUID}"/>'
    "</ocx:UnboundedGeometry>"
)
TRANSFORMATION = (
    '<ocx:Transformation><ocx:Origin coordinates="0 0 0" unit="b1"/>'
    '<ocx:PrimaryAxis direction="1 0 0"/><ocx:SecondaryAxis direction="0 1 0"/>'
    "</ocx:Transformation>"
)
PLATE_MATERIAL = (
    '<ocx:PlateMaterial localRef="b1" ocx:refType="ocx:MetallicMaterial">'
    f"<ocx:Thickness {q(0.01)}/></ocx:PlateMaterial>"
)
CATALOGUE_REF = '<ocx:CatalogueBracketRef localRef="b1" ocx:refType="ocx:CatalogueBracket"/>'
PARAMS = (
    f"<ocx:ArmLengthU {q(1)}/><ocx:ArmLengthV {q(1)}/>"
    '<ocx:UDirection direction="1 0 0"/><ocx:VDirection direction="0 1 0"/>'
    '<ocx:Origin coordinates="0 0 0" unit="b1"/>'
)
FLANGE = (
    f"<ocx:FlangeEdgeReinforcement><ocx:FlangeWidth {q(0.1)}/>"
    f"<ocx:Radius {q(0.02)}/></ocx:FlangeEdgeReinforcement>"
)


def bracket(content):
    return (
        f'<ocx:Bracket xmlns:ocx="{OCX_NS}" id="b1" ocx:GUIDRef="{GUID}">'
        f"{MASS}{content}</ocx:Bracket>"
    )


def mode1(topology=LIMITED_BY):
    return bracket(
        '<ocx:BracketParameters ocx:hasEdgeReinforcement="true" ocx:reinforcementType="Flanged">'
        f"{PARAMS}{FLANGE}</ocx:BracketParameters>"
        f"{PLATE_MATERIAL}{OUTER_CONTOUR}{UNBOUNDED}{topology}"
    )


def mode2(contour=OUTER_CONTOUR, unbounded="", topology=supports(3)):
    return bracket(f"{CATALOGUE_REF}{TRANSFORMATION}{PLATE_MATERIAL}{contour}{unbounded}{topology}")


def catalogue_bracket(params, params_tag="CatalogueBracketParameters", params_attrs=""):
    return (
        f'<ocx:CatalogueBracket xmlns:ocx="{OCX_NS}" id="b1" ocx:GUIDRef="{GUID}">'
        f"<ocx:{params_tag}{params_attrs}>{params}</ocx:{params_tag}>"
        f"{OUTER_CONTOUR}</ocx:CatalogueBracket>"
    )


@pytest.fixture(scope="module")
def schema():
    return xmlschema.XMLSchema(
        str(ROOT / "ocx" / "OCX_Schema.xsd"),
        locations={UNITSML_NS: os.path.abspath(ROOT / "ocx" / "unitsmlSchema_lite-0.9.18.xsd")},
    )


def errors(schema, doc):
    return [error.reason for error in schema.iter_errors(doc)]


@pytest.mark.parametrize(
    "topology",
    [LIMITED_BY, supports(3), supports(5)],
    ids=["limited-by", "3-supports", "5-supports"],
)
def test_mode1_bracket_is_valid(schema, topology):
    assert errors(schema, mode1(topology)) == []
```

- [ ] **Step 2: Run the tests (they must pass on the unchanged schema)**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: `3 passed`. If anything fails, the fixtures are wrong: fix them before continuing, because every later test relies on them.

- [ ] **Step 3: Commit**

```powershell
git add tests/test_bracket_schema.py
git commit -m "test: add bracket schema test harness with Mode 1 regression tests" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

---

### Task 2: Extract the `BracketSupports` group (refactor, no behaviour change)

**Files:**
- Modify: `ocx/OCX_Schema.xsd`, group `BracketTopology`, the `BracketParameters_T` `Origin` documentation and the `BracketCope_T` documentation

The Task 1 tests are the safety net: Mode 1 must stay valid with both `LimitedBy` and the ordered supports.

- [ ] **Step 1: Replace the `BracketTopology` group with `BracketSupports` plus `BracketTopology`**

Replace this whole block in `ocx/OCX_Schema.xsd`:
```xml
	<xs:group name="BracketTopology">
		<xs:annotation>
			<xs:documentation>Bracket topology: EITHER the legacy unordered LimitedBy set (DEPRECATED since 3.3.0) OR the ordered Support1Limit..SupportnLimit sequence, one element per bracket side, n = 3..5. Numbering scheme: the corners C1..Cn and sides S1..Sn are numbered counter-clockwise about the bracket normal (UDirection x VDirection, right-hand rule), starting at corner C1, which is the bracket Origin. Side Sk runs from corner Ck to corner Ck+1, and side Sn closes the contour back to C1. Every side is listed; a side that is not connected to another object (a free edge) is given by FreeEdgeCurve3D.</xs:documentation>
		</xs:annotation>
		<xs:choice>
			<xs:element ref="ocx:LimitedBy">
				<xs:annotation>
					<xs:documentation>DEPRECATED since 3.3.0 for Bracket: superseded by the ordered SupportNLimit elements. Retained for backward compatibility.</xs:documentation>
				</xs:annotation>
			</xs:element>
			<xs:sequence>
				<xs:element ref="ocx:Support1Limit"/>
				<xs:element ref="ocx:Support2Limit"/>
				<xs:element ref="ocx:Support3Limit"/>
				<xs:element ref="ocx:Support4Limit" minOccurs="0"/>
				<xs:element ref="ocx:Support5Limit" minOccurs="0"/>
			</xs:sequence>
		</xs:choice>
	</xs:group>
```
with:
```xml
	<xs:group name="BracketSupports">
		<xs:annotation>
			<xs:documentation>The ordered bracket supports Support1Limit..SupportnLimit, one element per bracket side, n = 3..5. Numbering scheme: the corners C1..Cn and sides S1..Sn are numbered counter-clockwise about the bracket normal (UDirection x VDirection, right-hand rule), starting at corner C1, which is the bracket Origin. Side Sk runs from corner Ck to corner Ck+1, and side Sn closes the contour back to C1. Every side is listed; a side that is not connected to another object (a free edge) is given by FreeEdgeCurve3D. Introduced in 3.3.0.</xs:documentation>
		</xs:annotation>
		<xs:sequence>
			<xs:element ref="ocx:Support1Limit"/>
			<xs:element ref="ocx:Support2Limit"/>
			<xs:element ref="ocx:Support3Limit"/>
			<xs:element ref="ocx:Support4Limit" minOccurs="0"/>
			<xs:element ref="ocx:Support5Limit" minOccurs="0"/>
		</xs:sequence>
	</xs:group>
	<xs:group name="BracketTopology">
		<xs:annotation>
			<xs:documentation>Bracket topology of an inline (Mode 1) bracket: EITHER the legacy unordered LimitedBy set (DEPRECATED since 3.3.0) OR the ordered BracketSupports sequence.</xs:documentation>
		</xs:annotation>
		<xs:choice>
			<xs:element ref="ocx:LimitedBy">
				<xs:annotation>
					<xs:documentation>DEPRECATED since 3.3.0 for Bracket: superseded by the ordered SupportNLimit elements. Retained for backward compatibility.</xs:documentation>
				</xs:annotation>
			</xs:element>
			<xs:group ref="ocx:BracketSupports"/>
		</xs:choice>
	</xs:group>
```

- [ ] **Step 2: Update the two numbering cross-references**

In `BracketParameters_T`, replace:
```xml
<xs:documentation>The origin or root point of the Bracket. It is also corner C1 of the bracket corner and side numbering (see BracketTopology).</xs:documentation>
```
with:
```xml
<xs:documentation>The origin or root point of the Bracket. It is also corner C1 of the bracket corner and side numbering (see BracketSupports).</xs:documentation>
```

In `BracketCope_T`, replace the text `Corners and sides are numbered as defined for BracketTopology.` with `Corners and sides are numbered as defined for BracketSupports.`

- [ ] **Step 3: Run the tests**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: `3 passed`.

- [ ] **Step 4: Commit**

```powershell
git add ocx/OCX_Schema.xsd
git commit -m "refactor: extract ordered bracket supports into BracketSupports group" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

---

### Task 3: Mode 2 requires `OuterContour` and `BracketSupports` and drops `UnboundedGeometry`

**Files:**
- Modify: `tests/test_bracket_schema.py` (append)
- Modify: `ocx/OCX_Schema.xsd`, `Bracket_T`

- [ ] **Step 1: Append the failing Mode 2 tests**

Append to `tests/test_bracket_schema.py`:
```python
def test_mode2_bracket_is_valid(schema):
    assert errors(schema, mode2()) == []


@pytest.mark.parametrize(
    "doc",
    [
        pytest.param(mode2(contour=""), id="missing-outer-contour"),
        pytest.param(mode2(topology=""), id="missing-supports"),
        pytest.param(mode2(topology=supports(2)), id="two-supports"),
        pytest.param(mode2(topology=LIMITED_BY), id="limited-by"),
        pytest.param(mode2(unbounded=UNBOUNDED), id="unbounded-geometry"),
    ],
)
def test_mode2_bracket_is_invalid(schema, doc):
    assert errors(schema, doc) != []
```

Each invalid case differs from the valid `mode2()` by exactly one change, and `UNBOUNDED` is proven valid content by the Mode 1 test. So each failure is caused by the rule under test.

- [ ] **Step 2: Run the tests to see the expected failures**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: FAIL. `test_mode2_bracket_is_valid` fails with "Unexpected child with tag 'ocx:OuterContour'", and `test_mode2_bracket_is_invalid[missing-outer-contour]` fails because that document is currently valid.

- [ ] **Step 3: Replace the Mode 1 and Mode 2 sequences in `Bracket_T`**

In `Bracket_T`, replace:
```xml
						<xs:annotation>
							<xs:documentation>Mode 1: inline bracket definition.</xs:documentation>
						</xs:annotation>
```
with:
```xml
						<xs:annotation>
							<xs:documentation>Mode 1: inline (directly instantiated) bracket definition. Required for brackets that are not planar, unreinforced catalogue brackets, e.g. flanged brackets (FlangeEdgeReinforcement), brackets with a faceplate or buckling stiffener (EdgeReinforcement), or non-planar brackets (UnboundedGeometry).</xs:documentation>
						</xs:annotation>
```

Then replace the whole Mode 2 sequence:
```xml
					<xs:sequence>
						<xs:annotation>
							<xs:documentation>Mode 2: occurrence of a catalogue bracket, introduced in 3.3.0. The Transformation maps the 2D catalogue space (z = 0) into 3D model space: its Origin is the position of corner C1 in the model, its PrimaryAxis is the model direction of catalogue +x (UDirection), and its SecondaryAxis is the model direction of catalogue +y; the bracket normal is PrimaryAxis x SecondaryAxis. The occurrence carries the variable data; the catalogue entry carries the invariant shape and parameters.</xs:documentation>
						</xs:annotation>
						<xs:element ref="ocx:CatalogueBracketRef"/>
						<xs:element ref="ocx:Transformation"/>
						<xs:element ref="ocx:PlateMaterial"/>
						<xs:element ref="ocx:Offset" minOccurs="0"/>
						<xs:element ref="ocx:UnboundedGeometry" minOccurs="0"/>
						<xs:group ref="ocx:BracketTopology" minOccurs="0"/>
						<xs:element ref="ocx:CutBy" minOccurs="0"/>
						<xs:element ref="ocx:InnerContour" minOccurs="0" maxOccurs="unbounded"/>
						<xs:element ref="ocx:StiffenedBy" minOccurs="0"/>
					</xs:sequence>
```
with:
```xml
					<xs:sequence>
						<xs:annotation>
							<xs:documentation>Mode 2: occurrence of a catalogue bracket, introduced in 3.3.0. The Transformation maps the 2D catalogue space (z = 0) into 3D model space: its Origin is the position of corner C1 in the model, its PrimaryAxis is the model direction of catalogue +x (UDirection), and its SecondaryAxis is the model direction of catalogue +y; the bracket normal is PrimaryAxis x SecondaryAxis. A catalogue bracket is planar and unreinforced: its surface is the plane through the Transformation Origin with normal PrimaryAxis x SecondaryAxis, bounded by the OuterContour. The catalogue entry carries the invariant parameters and the nominal 2D contour; the occurrence carries the placement, the final 3D OuterContour, the ordered supports, the material and the instance features (cut-outs, inner contours, stiffeners).</xs:documentation>
						</xs:annotation>
						<xs:element ref="ocx:CatalogueBracketRef"/>
						<xs:element ref="ocx:Transformation"/>
						<xs:element ref="ocx:PlateMaterial"/>
						<xs:element ref="ocx:Offset" minOccurs="0"/>
						<xs:element ref="ocx:OuterContour">
							<xs:annotation>
								<xs:documentation>The final (trimmed) bracket contour in 3D model space. It lies in the bracket plane defined by the Transformation.</xs:documentation>
							</xs:annotation>
						</xs:element>
						<xs:group ref="ocx:BracketSupports"/>
						<xs:element ref="ocx:CutBy" minOccurs="0"/>
						<xs:element ref="ocx:InnerContour" minOccurs="0" maxOccurs="unbounded"/>
						<xs:element ref="ocx:StiffenedBy" minOccurs="0"/>
					</xs:sequence>
```

- [ ] **Step 4: Run the tests**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: `9 passed`.

- [ ] **Step 5: Commit**

```powershell
git add ocx/OCX_Schema.xsd tests/test_bracket_schema.py
git commit -m "feat: Mode 2 bracket requires OuterContour and ordered supports, drops UnboundedGeometry" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

---

### Task 4: `CatalogueBracketParameters` without edge reinforcement

**Files:**
- Modify: `tests/test_bracket_schema.py` (append)
- Modify: `ocx/OCX_Schema.xsd`: `BracketParameters_T`, the new `CatalogueBracketParameters_T` / `CatalogueBracketParameters`, `CatalogueBracket` and `CatalogueBracket_T`

- [ ] **Step 1: Append the failing catalogue tests**

Append to `tests/test_bracket_schema.py`:
```python
@pytest.mark.parametrize(
    "params",
    [PARAMS, PARAMS + cope(1) + cope(2)],
    ids=["plain", "copes"],
)
def test_catalogue_bracket_is_valid(schema, params):
    assert errors(schema, catalogue_bracket(params)) == []


@pytest.mark.parametrize(
    "doc",
    [
        pytest.param(catalogue_bracket(PARAMS + FLANGE), id="flange"),
        pytest.param(
            catalogue_bracket(PARAMS, params_attrs=' ocx:hasEdgeReinforcement="false"'),
            id="has-edge-reinforcement",
        ),
        pytest.param(
            catalogue_bracket(PARAMS, params_attrs=' ocx:reinforcementType="FacePlate"'),
            id="reinforcement-type",
        ),
        pytest.param(catalogue_bracket(PARAMS + cope(1) + cope(1)), id="duplicate-cope-corner"),
        pytest.param(
            catalogue_bracket(
                PARAMS,
                params_tag="BracketParameters",
                params_attrs=' ocx:hasEdgeReinforcement="false"',
            ),
            id="bracket-parameters",
        ),
    ],
)
def test_catalogue_bracket_is_invalid(schema, doc):
    assert errors(schema, doc) != []


def test_mode1_bracket_parameters_still_require_has_edge_reinforcement(schema):
    doc = mode1().replace(' ocx:hasEdgeReinforcement="true"', "")
    assert errors(schema, doc) != []
```

- [ ] **Step 2: Run the tests to see the expected failures**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: FAIL. Both `test_catalogue_bracket_is_valid` cases fail (the element `ocx:CatalogueBracketParameters` is unknown), and `test_catalogue_bracket_is_invalid[bracket-parameters]` fails because that document is currently valid. The other tests pass.

- [ ] **Step 3: Turn the current `BracketParameters_T` into `CatalogueBracketParameters_T`**

Make these edits to the existing `<xs:complexType name="BracketParameters_T">` block:

1. Replace
   ```xml
   	<xs:complexType name="BracketParameters_T">
   		<xs:annotation>
   			<xs:documentation>Type definition of Common parameters defining bracket configurations used in shipbuilding.</xs:documentation>
   		</xs:annotation>
   ```
   with
   ```xml
   	<xs:complexType name="CatalogueBracketParameters_T">
   		<xs:annotation>
   			<xs:documentation>Type definition of the common bracket parameters without edge reinforcement data. Used directly by catalogue brackets, which are planar and unreinforced, and extended by BracketParameters_T. Introduced in 3.3.0.</xs:documentation>
   		</xs:annotation>
   ```
2. In the same type, delete the line
   ```xml
   			<xs:element ref="ocx:FlangeEdgeReinforcement" minOccurs="0"/>
   ```
   (the last element of the sequence, directly before `</xs:sequence>`).
3. In the same type, delete these two attribute lines:
   ```xml
   		<xs:attribute ref="ocx:hasEdgeReinforcement" use="required"/>
   ```
   and
   ```xml
   		<xs:attribute ref="ocx:reinforcementType"/>
   ```
   Keep `numberOfSupports` and `bracketShape`.

- [ ] **Step 4: Add the new `BracketParameters_T` and the `CatalogueBracketParameters` element**

Directly after the `</xs:complexType>` that closes `CatalogueBracketParameters_T` (that is, after the `bracketShape` attribute), insert:
```xml
	<xs:complexType name="BracketParameters_T">
		<xs:annotation>
			<xs:documentation>Type definition of Common parameters defining bracket configurations used in shipbuilding. From 3.3.0 it extends CatalogueBracketParameters_T with the edge reinforcement data; the content model is unchanged from 3.2.0.</xs:documentation>
		</xs:annotation>
		<xs:complexContent>
			<xs:extension base="ocx:CatalogueBracketParameters_T">
				<xs:sequence>
					<xs:element ref="ocx:FlangeEdgeReinforcement" minOccurs="0"/>
				</xs:sequence>
				<xs:attribute ref="ocx:hasEdgeReinforcement" use="required"/>
				<xs:attribute ref="ocx:reinforcementType"/>
			</xs:extension>
		</xs:complexContent>
	</xs:complexType>
	<xs:element name="CatalogueBracketParameters" type="ocx:CatalogueBracketParameters_T">
		<xs:annotation>
			<xs:documentation>Parameters of a catalogue bracket: the bracket parameters without edge reinforcement data. In catalogue space UDirection = (1, 0, 0), VDirection = (0, 1, 0) and Origin = (0, 0, 0) by convention. Introduced in 3.3.0.</xs:documentation>
		</xs:annotation>
		<xs:unique name="CatalogueBracketCopeCornerUnique">
			<xs:selector xpath="ocx:BracketCope"/>
			<xs:field xpath="@corner"/>
		</xs:unique>
	</xs:element>
```

- [ ] **Step 5: Use `CatalogueBracketParameters` in `CatalogueBracket_T` and update its documentation**

In `CatalogueBracket_T`, replace:
```xml
				<xs:sequence>
					<xs:element ref="ocx:BracketParameters"/>
					<xs:element ref="ocx:OuterContour">
```
with:
```xml
				<xs:sequence>
					<xs:element ref="ocx:CatalogueBracketParameters"/>
					<xs:element ref="ocx:OuterContour">
```

In the `CatalogueBracket` element documentation, replace:
```
so corners and sides are numbered counter-clockwise when viewed from +z. Introduced in 3.3.0.</xs:documentation>
```
with:
```
so corners and sides are numbered counter-clockwise when viewed from +z. The UDirection, VDirection and Origin of the CatalogueBracketParameters are therefore (1, 0, 0), (0, 1, 0) and (0, 0, 0); the placement in the model is given solely by the occurrence Transformation. Catalogue brackets are planar and unreinforced; reinforced (e.g. flanged) or non-planar brackets are instantiated directly (Bracket Mode 1). Introduced in 3.3.0.</xs:documentation>
```

- [ ] **Step 6: Run the tests**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -q`
Expected: `17 passed`.

- [ ] **Step 7: Commit**

```powershell
git add ocx/OCX_Schema.xsd tests/test_bracket_schema.py
git commit -m "feat: catalogue brackets use CatalogueBracketParameters without edge reinforcement" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

---

### Task 5: Changelog

**Files:**
- Modify: `CHANGELOG.md`, the `## [Unreleased] - 3.3.0` / `### Changed` section

- [ ] **Step 1: Add the entries**

Directly after the bullet that starts `* Bracket lap distance added per side:` (the last bullet of `### Changed`, before `### Deprecated (to be removed in 4.0.0)`), insert:
```markdown
* Bracket catalogue occurrence (``Bracket`` Mode 2): ``OuterContour`` (the final, trimmed contour in 3D model space) and the ordered supports ``Support1Limit``..``SupportnLimit`` are mandatory; ``LimitedBy`` and ``UnboundedGeometry`` are not allowed. The bracket surface is the plane defined by the occurrence ``Transformation``. The ordered supports are defined once in the new group ``BracketSupports``, used by Mode 1 (``BracketTopology``) and Mode 2.
* Catalogue brackets are planar and unreinforced: ``CatalogueBracket`` uses the new ``CatalogueBracketParameters`` (type ``CatalogueBracketParameters_T``), i.e. the bracket parameters without ``FlangeEdgeReinforcement``, ``hasEdgeReinforcement`` and ``reinforcementType``. ``BracketParameters_T`` extends ``CatalogueBracketParameters_T`` with these, so inline (Mode 1) brackets are unchanged. Reinforced (e.g. flanged) or non-planar brackets must be instantiated directly (Mode 1).
```

- [ ] **Step 2: Commit**

```powershell
git add CHANGELOG.md
git commit -m "docs: changelog for bracket catalogue occurrence changes" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

---

### Task 6: Final verification

- [ ] **Step 1: Run the full test module**

Run: `uv run --no-project --with pytest --with xmlschema pytest tests -v`
Expected: 17 tests, all PASSED.

- [ ] **Step 2: Confirm no stray references to the old numbering location**

Run:
```powershell
Select-String ocx\OCX_Schema.xsd -Pattern 'see BracketTopology|defined for BracketTopology' | Measure-Object | % Count
```
Expected: `0`.

- [ ] **Step 3: Review the diff**

Run: `git --no-pager diff working_draft --stat`
Expected: only `ocx/OCX_Schema.xsd`, `tests/test_bracket_schema.py`, `CHANGELOG.md` and the spec/plan documents changed.
