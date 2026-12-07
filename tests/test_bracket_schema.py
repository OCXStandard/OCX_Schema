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
OCX_NS = "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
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
        pytest.param(
            catalogue_bracket(
                PARAMS + FLANGE,
                params_attrs=' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
                ' xsi:type="ocx:BracketParameters_T" ocx:hasEdgeReinforcement="true"',
            ),
            id="xsi-type-bracket-parameters",
        ),
    ],
)
def test_catalogue_bracket_is_invalid(schema, doc):
    assert errors(schema, doc) != []


def test_mode1_bracket_parameters_still_require_has_edge_reinforcement(schema):
    doc = mode1().replace(' ocx:hasEdgeReinforcement="true"', "")
    assert errors(schema, doc) != []
