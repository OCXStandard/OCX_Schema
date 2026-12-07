from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from xml.etree.ElementTree import QName

from xsdata.models.datatype import XmlDate, XmlDateTime


class LangValue(Enum):
    VALUE = ""


@dataclass(slots=True, kw_only=True)
class BuilderInformationT:
    """
    Attributes:
        yard: Name of the construction yard.
        designer: The name of the designer of the vessel.
        owner: Contractor of the vessel.
        year_of_build: Keel laying date.
    """

    class Meta:
        name = "BuilderInformation_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    yard: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    designer: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    owner: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    year_of_build: None | XmlDate = field(
        default=None,
        metadata={
            "name": "yearOfBuild",
            "type": "Attribute",
        },
    )


class CatalogueBracketParametersTBracketShape(Enum):
    """
    Attributes:
        TRIANGULAR: A three-sided bracket with two support arms.
        RECTANGULAR: A four-sided bracket, typically connecting parallel
            structures.
    """

    TRIANGULAR = "Triangular"
    RECTANGULAR = "Rectangular"


class CatalogueBracketTConnectionKind(Enum):
    PLATE_PLATE = "PlatePlate"
    PLATE_STIFFENER_WEB = "PlateStiffenerWeb"
    PLATE_STIFFENER_FLANGE = "PlateStiffenerFlange"
    PLATE_EDGE_REINFORCEMENT = "PlateEdgeReinforcement"
    STIFFENER_FLANGE_STIFFENER_FLANGE = "StiffenerFlangeStiffenerFlange"
    STIFFENER_WEB_STIFFENER_WEB = "StiffenerWebStiffenerWeb"
    STIFFENER_EDGE_REINFORCEMENT = "StiffenerEdgeReinforcement"
    EDGE_REINFORCEMENT_EDGE_REINFORCEMENT = (
        "EdgeReinforcementEdgeReinforcement"
    )
    MULTI_LIMIT = "MultiLimit"


class CellBoundaryTRefType(Enum):
    OCX_PANEL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Panel"
    )
    OCX_PLATE = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Plate"
    )
    OCX_STIFFENER = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Stiffener"
    )
    OCX_EDGE_REINFORCEMENT = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}EdgeReinforcement"
    )
    OCX_PILLAR = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Pillar"
    )


@dataclass(slots=True, kw_only=True)
class ClassNotationT:
    """
    Type definition of ClassNotation.

    Attributes:
        hull: The notation given to the hull of the ship by the
            classification society as a result of its approval
            activities done on the hull.
        machinery: The notation given to the machinery on the ship by
            the classification society as a result of its approval
            activities done on the machinery.
        ice_class: The type of class notation given to the ship
            indicating the ice conditions in which the ship has been
            approved to operate.
        service_area: The area or route in which the ship operates.
            NOTE: This may include information about waterway, wave,
            weather and wind conditions.
        service_factor: The service area of the ship and the waves that
            occur in that area. The service factor should be in the
            range of 0.5 to 1.0.
        additional_notations: Additional notations assigned by the
            society.
    """

    class Meta:
        name = "ClassNotation_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    hull: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    machinery: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ice_class: None | str = field(
        default=None,
        metadata={
            "name": "iceClass",
            "type": "Attribute",
        },
    )
    service_area: None | str = field(
        default=None,
        metadata={
            "name": "serviceArea",
            "type": "Attribute",
        },
    )
    service_factor: None | float = field(
        default=None,
        metadata={
            "name": "serviceFactor",
            "type": "Attribute",
        },
    )
    additional_notations: None | str = field(
        default=None,
        metadata={
            "name": "additionalNotations",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class ClassParametersT:
    """
    Information that specifies design and intended performance
    characteristics of the ship in accordance with classification society
    rules and statutory regulations (see ISO 10303-218, section 4.2.36).

    Attributes:
        block_coefficient_class: The ratio of the moulded displacement
            volume to the volume of a block that has its length equal to
            the length class, its breadth equal to the moulded breadth
            and its depth equal to the scantlings draught (see ISO
            10303-218, section 4.2.32.1).
        design_speed_ahead: The forward speed at which the ship is
            designed to operate (see ISO 10303-218, section 4.2.32.2).
        design_speed_astern: The reverse speed at which the ship is
            designed to operate (see ISO 10303-218, section 4.2.32.3).
        length_solas: A length measurement for the ship measured in
            accordance with IMO IC110E (see ISO 10303-218, section
            4.2.32.5).
        length_class: A length measurement for the ship that is defined
            in classification society rules (see ISO 10303-218, section
            4.2.32.4).
        scantlings_draught: The summer load draught used by the
            classification society in its calculations for structural
            integrity and strength (see ISO 10303-218, section
            4.2.32.6).
    """

    class Meta:
        name = "ClassParameters_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    block_coefficient_class: float = field(
        metadata={
            "name": "blockCoefficientClass",
            "type": "Attribute",
        }
    )
    design_speed_ahead: None | float = field(
        default=None,
        metadata={
            "name": "designSpeedAhead",
            "type": "Attribute",
        },
    )
    design_speed_astern: None | float = field(
        default=None,
        metadata={
            "name": "designSpeedAstern",
            "type": "Attribute",
        },
    )
    length_solas: float = field(
        metadata={
            "name": "lengthSolas",
            "type": "Attribute",
        }
    )
    length_class: float = field(
        metadata={
            "name": "lengthClass",
            "type": "Attribute",
        }
    )
    scantlings_draught: float = field(
        metadata={
            "name": "scantlingsDraught",
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class Description:
    """
    Contains a description of the component its parent represents.

    The description is stored as a string. You can use this element for
    whatever purposes you require. This element can be used inside many OCX
    XML elements but is optional.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    value: str = field(default="")


@dataclass(slots=True, kw_only=True)
class DescriptionT:
    class Meta:
        name = "Description_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


class FlangeEdgeReinforcementTFlangeDirection(Enum):
    """
    Attributes:
        WITH_NORMAL: The flange points along the bracket surface normal.
        AGAINST_NORMAL: The flange points against the bracket surface
            normal.
    """

    WITH_NORMAL = "WithNormal"
    AGAINST_NORMAL = "AgainstNormal"


@dataclass(slots=True, kw_only=True)
class HeaderT:
    """
    Type definition for the Header information for an XML instance.

    Attributes:
        time_stamp: Time stamp of the instance.
        name: Name of the XML instance.
        author: Name of author.
        originating_system: Name of originating system or application.
        organization: Name of originating organization.
        application_version: Version of originating application.
        documentation: Documentation of the content of the XML file.
    """

    class Meta:
        name = "Header_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    time_stamp: XmlDateTime = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    author: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    originating_system: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    organization: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    application_version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    documentation: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class KnotVectorT:
    """
    Type definition of the NURBS knot vector.

    Attributes:
        value: The list of knots separated by white space. Knots must be
            provided in non-decreasing order; a knot value may be
            repeated to express multiplicity.
    """

    class Meta:
        name = "KnotVector_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    value: list[float] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )


class MaterialRefTypeT(Enum):
    """
    The allowed refType values of a material reference.

    Attributes:
        OCX_METALLIC_MATERIAL:
        OCX_MATERIAL: DEPRECATED since 3.3.0, use ocx:MetallicMaterial.
            Will be removed in 4.0.0.
    """

    OCX_METALLIC_MATERIAL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}MetallicMaterial"
    )
    OCX_MATERIAL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Material"
    )


@dataclass(slots=True, kw_only=True)
class Point3DT:
    """
    Type definition of a compact definition of a point in 3D space composed
    of a list of 3 X, Y and Z coordinate values all of same unit given by
    the unit ID.
    """

    class Meta:
        name = "Point3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    coordinates: list[float] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    unit: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class QuantityT:
    """
    Type definition of the abstract base class for all types with values
    carrying a unit: Q = v * u.

    Attributes:
        numericvalue: The numerical value of the quantity.
        unit: The reference to the unitsML reference unit.
    """

    class Meta:
        name = "Quantity_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    numericvalue: float = field(
        metadata={
            "type": "Attribute",
        }
    )
    unit: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class ReferenceBaseT:
    """
    Type definition.

    Attributes:
        local_ref: References to XML objects in the scope of the current
            file (internal references)
        guidref: The GUID of the referenced entity, if the entity
            carries a GUID. Required on references derived from
            GUIDReferenceBase_T or GUIDBoundedRef_T.
    """

    class Meta:
        name = "ReferenceBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    local_ref: str = field(
        metadata={
            "name": "localRef",
            "type": "Attribute",
        }
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class ReferencePlaneT:
    """
    Type definition of the concept of a reference plane which is typically
    used to define an unbounded geometry.
    """

    class Meta:
        name = "ReferencePlane_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ShipDesignationT:
    """
    The different types of identification given to the ship in order that
    it can be categorised by any shipping related organisation.

    It contains the minimal information which might be available about the
    ship.

    Attributes:
        ship_name: The name of the ship assigned by the owner.
        call_sign: The unique life-cycle identifier assigned to the ship
            by the flag state for radio communication.
        number_imo: A unique identification of a vessel according to IMO
            resolution A.600(15). It is made of the three letters “IMO”
            in front of the Lloyd’s Register number. This is a unique
            seven-digit number that is assigned to propelled, sea-going
            merchant ships of 100 GT and above upon keel laying (with
            some exceptions), see: IACS Procedural Requirements No. 11,
            IACS Procedure for Assigning Date of Build, 1996.
            https://www.imo.org/en/OurWork/IIIS/Pages/IMO-
            Identification-Number-Schemes.aspx: Information on IMO ship
            identification number scheme on the website of the IMO.
        ship_type: Optional string indicating the ship type.
    """

    class Meta:
        name = "ShipDesignation_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ship_name: str = field(
        metadata={
            "name": "shipName",
            "type": "Attribute",
        }
    )
    call_sign: None | str = field(
        default=None,
        metadata={
            "name": "callSign",
            "type": "Attribute",
        },
    )
    number_imo: None | str = field(
        default=None,
        metadata={
            "name": "numberIMO",
            "type": "Attribute",
        },
    )
    ship_type: None | str = field(
        default=None,
        metadata={
            "name": "shipType",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class StatutoryDataT:
    """
    Type definition of vessel data related to the flag state.

    Attributes:
        port_registration: The national home port of the ship. The port
            of registration lies within the jurisdiction of the flag
            state (see ISO 10303-215, section 4.2.142.5).
        flag_state: The national authority with which the ship is
            registered (see ISO 10303-215, section 4.2.142.3).
    """

    class Meta:
        name = "StatutoryData_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    port_registration: None | str = field(
        default=None,
        metadata={
            "name": "portRegistration",
            "type": "Attribute",
        },
    )
    flag_state: None | str = field(
        default=None,
        metadata={
            "name": "flagState",
            "type": "Attribute",
        },
    )


class UnboundedSurfaceRefTRefType(Enum):
    OCX_SURFACE = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Surface"
    )
    OCX_SURFACE_COLLECTION = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}SurfaceCollection"
    )


@dataclass(slots=True, kw_only=True)
class Vector3DT:
    """
    Type definition of a unit vector.

    Attributes:
        direction: The unit vector components.
    """

    class Meta:
        name = "Vector3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    direction: list[float] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class VoluntaryThicknessAddition:
    """
    Voluntary thickness addition is the thickness that is voluntarily added
    by the owner or builder as extra margin against corrosion wastage,
    beyond what is required by the applicable rules.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


class BulkCargoTypeValue(Enum):
    """
    Attributes:
        CEMENT: The bulk cargo is cement.
        COAL: The bulk cargo is coal.
        FISH: The bulk cargo is fish.
        GENERAL: The bulk cargo is of a general, non-specific type.
        GRAIN: The bulk cargo is grain.
        MUD: The bulk cargo is mud.
        ORE: The bulk cargo is ore.
        SUGAR: The bulk cargo is sugar.
        TIMBER: The bulk cargo is timber.
        UNSPECIFIED: The bulk cargo is of an unspecified type.
    """

    CEMENT = "cement"
    COAL = "coal"
    FISH = "fish"
    GENERAL = "general"
    GRAIN = "grain"
    MUD = "mud"
    ORE = "ore"
    SUGAR = "sugar"
    TIMBER = "timber"
    UNSPECIFIED = "unspecified"


class ClassificationSociety(Enum):
    """
    Enumeration of abbreviations for all Classification Societies.

    Attributes:
        ABS: American Bureau of Shipping.
        BK: Biro Klasifikasi Indonesia.
        BKR: Bulgarski Koraben Registar.
        BV: Bureau Veritas.
        CCS: China Classification Society.
        CR: China Register.
        CRS: Croatian Register of Shipping.
        CSC: Choson Classification Society.
        CSLPR: Cesky a Slovensky Lodni a Prumyslovy Registr.
        DNV: Det Norske Veritas.
        DSRK: Deutsche Schiffs-Revision und Klassifikation.
        FN: Fidenavis S.A.
        GL: Germanischer Lloyd.
        HR: Hellenic Register of Shipping.
        IRS: Indian Register of Shipping.
        KR: Korean Register of Shipping.
        LR: Lloyd’s Register.
        NK: Nippon Kaiji Kyokai.
        PRS: Polish Register of Shipping.
        RCB: Registro Cubano de Buques.
        RDS: Regjistri Detar Shqiptar.
        RINA: RINA Services S.p.A.
        RINAVE: Registro Internacional Naval, SA.
        RNR: Registrul Naval Roman.
        RR: Rechnoj Registr R.F.
        RRR: Russian River Register.
        RS: Russian Maritime Register of Shipping.
        TL: Turk Loydu Vakfi.
        UR: Shipping Register of Ukraine.
        VL: DNV GL.
        VR: Vietnam Register of Shipping.
        OTHER: Any other society not in the list.
    """

    ABS = "ABS"
    BK = "BK"
    BKR = "BKR"
    BV = "BV"
    CCS = "CCS"
    CR = "CR"
    CRS = "CRS"
    CSC = "CSC"
    CSLPR = "CSLPR"
    DNV = "DNV"
    DSRK = "DSRK"
    FN = "FN"
    GL = "GL"
    HR = "HR"
    IRS = "IRS"
    KR = "KR"
    LR = "LR"
    NK = "NK"
    PRS = "PRS"
    RCB = "RCB"
    RDS = "RDS"
    RINA = "RINA"
    RINAVE = "RINAVE"
    RNR = "RNR"
    RR = "RR"
    RRR = "RRR"
    RS = "RS"
    TL = "TL"
    UR = "UR"
    VL = "VL"
    VR = "VR"
    OTHER = "OTHER"


class CompartmentPurposeValue(Enum):
    """
    Attributes:
        ACCESS_TRUNK: The compartment is designed to be used as an
            access trunk.
        AFT_PEAK_TANK: The compartment is a tank aft of the aftmost
            bulkhead of the ship.
        AUXILIARY_ENGINE_ROOM: The compartment is designed to be used as
            an auxiliary engine room space.
        BALLAST_TANK: The compartment is a watertight compartment to
            hold water ballast.
        BATTERY_ROOM: The compartment is designated for batteries.
        BERTHING_COMPARTMENT: The compartment is designed to be used as
            a berthing space.
        BOILER_ROOM: The compartment is designated for boilers.
        BOTTOM_WING_TANK: The compartment is a tank located between the
            ship side/bottom and a sloping longitudinal bulkhead.
        BOW_THRUSTER_ROOM: The compartment is designed to be used as the
            bow thruster room.
        CABIN: The compartment is designed to be used as a cabin space.
        CARGO_COMPARTMENT: The compartment is designed to carry liquid,
            bulk, or containerized goods. NOTE 1: These goods may be
            consumed during the voyage, as in the case of food or fuel,
            or they may be temporarily stored for transport between
            ports. NOTE 2: A tank compartment may also be used for the
            storage or transportation of liquid cargo.
        CENTRE_TANK: The compartment is a tank that occupies a large
            part of a ship cross section and that is symmetrical to the
            ship centre line. EXAMPLE: Crude oil tankers often have
            several centre tanks.
        CHAINLOCKER: The compartment is where anchor chain is stored.
        COFFERDAM: The compartment is a narrow void space between two
            bulkheads or floors that prevents leakage between the
            adjoining compartments.
        COMPRESSOR_ROOM: The compartment is designated for compressors.
        CONTROL: The compartment is designed to be used for ship command
            and control functions.
        CROSSOVER_TANK: The compartment is a tank used for dynamic
            stabilisation of the ship.
        DECK_TANK: The compartment is an independent tank located on the
            main deck.
        DEEP_TANK: The compartment is a tank extending from the bottom
            or inner bottom up to, or higher than, the lower deck. A
            deep tank is often fitted with hatches so that they may also
            be used for dry cargo in lieu of fuel oil, ballast water, or
            liquid cargo.
        DIVING_WELL: The compartment is a space for divers to exit to
            the sea through a hatch in the bottom of the vessel.
        DOUBLE_BOTTOM_AND_SIDE_TANK: The compartment is a tank located
            between the outer and inner bottom and bounded by an outer
            and inner side of the ship.
        DOUBLE_BOTTOM_TANK: The compartment is a tank located between
            the outer and inner bottom of the ship.
        DOUBLE_SIDE_TANK: The compartment is a tank between the outer
            ship side and the inner ship side.
        DRILL_WELL: The compartment is a space for drilling through an
            opening in the bottom of the vessel.
        DUCT_KEEL: The compartment is located between the bottom and the
            inner bottom running along the centre line of the ship.
        ELECTRIC_MOTOR_ROOM: The compartment is designated for electric
            motors.
        EMERGENCY_FIRE_PUMP_ROOM: The compartment is designated for
            emergency fire pumps.
        EQUIPMENT_ROOM: The compartment is designated to be used as an
            equipment room.
        ESCAPE_TRUNK: The compartment is a vertical trunk fitted with a
            ladder to permit personnel to escape if trapped. Usually
            provided from the after end of the shaft tunnel to topside
            spaces.
        FORE_PEAK_TANK: The compartment is a tank located forward of the
            foremost bulkhead of the ship.
        FORECASTLE: The compartment is a superstructure fitted at the
            extreme forward end of the upper deck.
        HABITABLE_COMPARTMENT: The compartment is designed as a
            habitable space, which is primarily designated as suitable
            for occupancy by humans. Passenger safety and comfort are
            subject to international, national, class society, or other
            regulations usually covered by product specifications and
            applicable class and register notations.
        HEELING_TANK: The compartment is a tank used for adjusting the
            heeling of the ship.
        HOPPER_TANK: The compartment is a tank located between the ship
            side/bottom and a sloping longitudinal bulkhead.
        INSULATED_TANK: The compartment is a container constructed to
            hold one or more thermally insulated tanks for liquids.
        LOUNGE: The compartment is designed to be used as a lounge
            space.
        MACHINERY_COMPARTMENT: The compartment is designed to contain
            machinery for the operation of the ship or in support of its
            mission. EXAMPLE: Engine room and bow thruster room are
            types of machinery compartments.
        MAIN_ENGINE_ROOM: The compartment is designed to be used as the
            main engine room.
        MEDICAL: The compartment is designed to be used as a medical
            space.
        PASSAGEWAY: The compartment is designed to be used as a
            passageway.
        POOP: The compartment is a superstructure fitted at the after
            end of the upper deck.
        PUMP_ROOM: The compartment is designated for pumps.
        RUDDER_TRUNK: The compartment is the trunk housing the rudder
            shaft.
        SEPARATOR_ROOM: The compartment is designated for separators.
        SETTLING_TANK: The compartment is a fuel oil tank used for
            separating entrained water from oil.
        SHAFT_TUNNEL: The compartment is a watertight enclosure for the
            propeller shafting, large enough to walk in, extending aft
            from the engine room to provide access and protection to the
            shafting. Also known as a shaft alley.
        SIDE_TANK: The compartment is a tank located between the ship
            side and a longitudinal bulkhead.
        SIDE_WING_TANK: The compartment is a tank located between the
            ship side/bottom and a longitudinal bulkhead.
        STABILISER_ROOM: The compartment is designated for stabilisers.
        STABILITY_TANK: The compartment is a tank used for dynamic
            stabilisation of the ship.
        STEERING_GEAR_ROOM: The compartment is designated for steering
            gear.
        STERN_TANK: The compartment is a tank located at the aftmost
            location in the ship.
        STOOL_TANK: The compartment is a tank in the closed hull
            structure at either upper or lower end of a transverse
            bulkhead.
        TANK: The compartment is designed to carry liquids used in the
            mission of the ship, or for the storage of liquid cargoes
            transported by the ship. EXAMPLE: Fuels for propulsion of
            the ship, potable water for the passengers and crew, waste
            products, petroleum product cargo, and fuel for aircraft
            supported by the ship are carried in tank compartments.
        THRUSTER_ROOM: The compartment is designated for thrusters.
        TOP_WING_TANK: The compartment is a tank located between the
            ship side/deck and a sloping longitudinal bulkhead.
        TRIMMING_TANK: The compartment is a tank located near the ends
            of a ship. Seawater or fuel oil is carried in such tanks as
            necessary to change trim.
        TRUNK: The compartment is a vertical or inclined space or
            passage formed by bulkheads or casings, extending one or
            more deck heights, around openings in the decks, through
            which access can be obtained and cargo or stores handled, or
            ventilation provided without disturbing or interfering with
            the contents or arrangements of the adjoining spaces.
        USER_DEFINED: The compartment function is other than one of the
            pre-defined values and is specified by the
            userDefinedPurpose attribute.
        VOID: The compartment is designed as an inaccessible, closed
            space that is never used to carry cargo or to be regularly
            occupied by humans. The main uses of a void compartment are
            segregating the cargo and fluids that are necessary to
            operate the ship, or to provide emergency access to other
            spaces.
        WATERJET_ROOM: The compartment is designated for water jets.
        WHEELHOUSE: The compartment is designated for primary steerage
            and control of the ship. Also known as the bridge.
        WING_TANK: The compartment is a tank located well outboard
            adjacent to the side shell plating, often consisting of a
            continuation of the double bottom up the sides to a deck or
            flat.
    """

    ACCESS_TRUNK = "access_trunk"
    AFT_PEAK_TANK = "aft_peak_tank"
    AUXILIARY_ENGINE_ROOM = "auxiliary_engine_room"
    BALLAST_TANK = "ballast_tank"
    BATTERY_ROOM = "battery_room"
    BERTHING_COMPARTMENT = "berthing_compartment"
    BOILER_ROOM = "boiler_room"
    BOTTOM_WING_TANK = "bottom_wing_tank"
    BOW_THRUSTER_ROOM = "bow_thruster_room"
    CABIN = "cabin"
    CARGO_COMPARTMENT = "cargo_compartment"
    CENTRE_TANK = "centre_tank"
    CHAINLOCKER = "chainlocker"
    COFFERDAM = "cofferdam"
    COMPRESSOR_ROOM = "compressor_room"
    CONTROL = "control"
    CROSSOVER_TANK = "crossover_tank"
    DECK_TANK = "deck_tank"
    DEEP_TANK = "deep_tank"
    DIVING_WELL = "diving_well"
    DOUBLE_BOTTOM_AND_SIDE_TANK = "double_bottom_and_side_tank"
    DOUBLE_BOTTOM_TANK = "double_bottom_tank"
    DOUBLE_SIDE_TANK = "double_side_tank"
    DRILL_WELL = "drill_well"
    DUCT_KEEL = "duct_keel"
    ELECTRIC_MOTOR_ROOM = "electric_motor_room"
    EMERGENCY_FIRE_PUMP_ROOM = "emergency_fire_pump_room"
    EQUIPMENT_ROOM = "equipment_room"
    ESCAPE_TRUNK = "escape_trunk"
    FORE_PEAK_TANK = "fore_peak_tank"
    FORECASTLE = "forecastle"
    HABITABLE_COMPARTMENT = "habitable_compartment"
    HEELING_TANK = "heeling_tank"
    HOPPER_TANK = "hopper_tank"
    INSULATED_TANK = "insulated_tank"
    LOUNGE = "lounge"
    MACHINERY_COMPARTMENT = "machinery_compartment"
    MAIN_ENGINE_ROOM = "main_engine_room"
    MEDICAL = "medical"
    PASSAGEWAY = "passageway"
    POOP = "poop"
    PUMP_ROOM = "pump_room"
    RUDDER_TRUNK = "rudder_trunk"
    SEPARATOR_ROOM = "separator_room"
    SETTLING_TANK = "settling_tank"
    SHAFT_TUNNEL = "shaft_tunnel"
    SIDE_TANK = "side_tank"
    SIDE_WING_TANK = "side_wing_tank"
    STABILISER_ROOM = "stabiliser_room"
    STABILITY_TANK = "stability_tank"
    STEERING_GEAR_ROOM = "steering_gear_room"
    STERN_TANK = "stern_tank"
    STOOL_TANK = "stool_tank"
    TANK = "tank"
    THRUSTER_ROOM = "thruster_room"
    TOP_WING_TANK = "top_wing_tank"
    TRIMMING_TANK = "trimming_tank"
    TRUNK = "trunk"
    USER_DEFINED = "user_defined"
    VOID = "void"
    WATERJET_ROOM = "waterjet_room"
    WHEELHOUSE = "wheelhouse"
    WING_TANK = "wing_tank"


class CurveFormEnum(Enum):
    """
    Enumerator of NURBS curve forms.

    Attributes:
        UNKNOWN: An unknown curve form.
        OPEN: An open curve form.
        CLOSED: A closed curve form with C0 continuity.
        PERIODIC: A closed curve form with C1 continuity.
    """

    UNKNOWN = "Unknown"
    OPEN = "Open"
    CLOSED = "Closed"
    PERIODIC = "Periodic"


class FreeboardTypeValue(Enum):
    """
    Attributes:
        A: A type A ship is one which is designed to carry only liquid
            cargoes in bulk, and in which cargo tanks have only small
            access openings closed by watertight gasketed covers of
            steel or equivalent material.
        B: All ships which do not come within the provisions regarding
            Type A ships shall be considered as Type B ships.
    """

    A = "A"
    B = "B"


class FunctionTypeValue(Enum):
    """
    Attributes:
        BRACKET: A supporting plate.
        BRACKET_END_BRACKET: A bracket attached to the end of stiffener.
        BRACKET_TRIPPING: A bracket used to support a load bearing
            element in between primary supporting members.
        CASING: Casing is the covering or bulkhead around or about any
            space for protection.
        CASING_ENGINE_ROOM: Casing is the covering or bulkhead
            protection.
        DECK: Deck Structure is the deck plating with stiffeners,
            girders and supporting pillars.
        DECK_ACCOMMODATION_DECK: Deck Structure is the deck plating with
            stiffeners, girders and supporting pillars.
        DECK_CARGO_DECK: Deck Structure is the deck plating with
            stiffeners, girders and supporting pillars.
        DECK_CROSS_DECK: Cross Deck is the area between cargo hatches.
        DECK_CROSS_TIES: Cross Ties are used to support the longitudinal
            bulkheads of oil tankers against hydrostatic and
            hydrodynamic loads.
        DECK_FLOOR: Floor is a bottom transverse member.
        DECK_WEATHER_DECK: Weather deck is normally the uppermost
            complete deck exposed to weather and sea, which has
            permanent means of closing all exposed openings.
        DECK_FORECASTLE_DECK: Forecastle deck is a deck attached to the
            short superstructure situated at the bow.
        DECK_FREEBOARD_DECK: Free board deck is the first deck above the
            waterline.
        DECK_GIRDER: Deck Structure is the deck plating with primary
            girder members.
        DECK_INNER_BOTTOM_DECK: Deck Structure is the deck plating with
            stiffeners, girders and supporting pillars.
        DECK_PLATFORM_DECK: Deck Structure is the deck plating with
            stiffeners, girders and supporting pillars.
        DECK_POOP_DECK: Poop Deck is the first deck above the shelter
            deck at aft end of a ship.
        DECK_STRENGTH_DECK: Strength Deck is normally the uppermost
            continuous deck. After special consideration of its
            effectiveness, another deck may be defined as strength deck.
        DECK_SUPERSTRUCTURE_DECK: Superstructure is a decked structure
            on the free-board deck extending for at least 92% of the
            breadth of the ship.
        DECK_TRUNK_DECK: Deck Structure is the deck plating with
            stiffeners, girders and supporting pillars.
        DECK_TWEEN_DECK: Tween Decks is an abbreviation of between
            decks, placed between the upper deck and the tank top in the
            cargo holds.
        DECK_WHEELHOUSE_DECK: Deck House is a structure on the free-
            board or superstructure deck not extending from side to side
            of the ship.
        FOUNDATION: Supporting foundation structure.
        FOUNDATION_ENGINE: Engine foundation including foundation top
            plate.
        HATCHWAY_COAMING: Hatch Coaming is the vertical plating built
            around the hatchways to prevent water from entering the hold
            and to serve as a framework for the hatch covers.
        HATCHWAY_COAMING_END_COAMING: Hatch Coaming is the vertical
            plating built around the hatchways to prevent water from
            entering the hold and to serve as a framework for the hatch
            covers.
        HATCHWAY_COAMING_SIDE_COAMING: Hatch Coaming is the vertical
            plating built around the hatchways to prevent water from
            entering the hold and to serve as a framework for the hatch
            covers.
        HATCH_COVER: Hatch Covers are wooden or steel covers fitted over
            a hatchway to prevent the ingress of water into the ship's
            hold and may also be the supporting structure for deck
            cargo.
        HATCH_COVER_HATCH_TOP: Hatch Covers are wooden or steel covers
            fitted over a hatchway to prevent the ingress of water into
            the ship's hold and may also be the supporting structure for
            deck cargo.
        LONGITUDINAL: Longitudinal stiffening system.
        LONGITUDINAL_BULKHEAD: Bulkhead Structure longitudinal bulkhead
            plating with stiffeners and girders.
        LONGITUDINAL_CENTERLINE_BULKHEAD: Bulkhead Structure
            longitudinal bulkhead plating with stiffeners and girders.
        LONGITUDINAL_GIRDER: Girder is a collective term for primary
            supporting structural members.
        LONGITUDINAL_CENTERLINE_GIRDER: Girder is a collective term for
            primary supporting structural members.
        LONGITUDINAL_CENTERLINE_SIDE_GIRDER: Girder is a collective term
            for primary supporting structural members.
        LONGITUDINAL_DOUBLE_BOTTOM: Double Bottom Structure is the shell
            plating with stiffeners below the top of the inner bottom
            and other elements below and including the inner bottom
            plating.
        LONGITUDINAL_TOP_TANK: A top tank used for ballast or for
            stability typically used in container vessels.
        LONGITUDINAL_HOPPER_SIDE_LOWER: Hopper Side Tanks are tanks used
            for ballast or for stability when carrying certain cargoes
            in bulk carriers. Also referred to as lower wing ballast
            tanks.
        LONGITUDINAL_HOPPER_SIDE_UPPER: Hopper Side Tanks are tanks used
            for ballast or for stability when carrying certain cargoes
            in bulk carriers. Also referred to as upper wing ballast
            tanks.
        LONGITUDINAL_INNER_BOTTOM: Longitudinal stiffening system in
            inner bottom.
        LONGITUDINAL_LOWER_STOOL_BOTTOM_PLATE: Stool is a structure
            supporting cargo hold and tank bulkheads.
        LONGITUDINAL_LOWER_STOOL_TOP_PLATE: Stool is a structure
            supporting cargo hold and tank bulkheads.
        LONGITUDINAL_LOWER_STOOL: Stool is a structure supporting cargo
            hold and tank bulkheads.
        LONGITUDINAL_SIDE_GIRDER: Longitudinal stiffening system.
        LONGITUDINAL_STRINGER: Longitudinal (flat) stiffening system.
        LONGITUDINAL_SIDE_STRINGER: Longitudinal (flat) stiffening
            system at side.
        LONGITUDINAL_SKEG: Narrow vertical part added to the hull in the
            stern.
        LONGITUDINAL_UPPER_STOOL: Supporting structure for transverse
            bulkhead.
        LONGITUDINAL_WASH_BULKHEAD: Wash Bulkhead is a perforated or
            partial bulkhead in a tank.
        PLATING_LUG: A lug or collar plate used to support a stiffener
            penetrating a primary supporting member.
        PLATING_GUSSET: Gusset is a triangular plate, usually fitted to
            distribute forces at a strength connection between two
            structural members.
        PLATING_SHEDDER: Shedder Plates are slanted plates fitted in dry
            cargo holds to prevent undesired pockets of cargo. The term
            is also commonly applied to slanted plates that are fitted
            to improve the structural stability of corrugated bulkheads
            and framing members.
        SHEER_STRAKE: Sheer strake is the top strake of a ship's side
            shell plating.
        SHELL: The watertight shell plating of the hull.
        SHELL_BILGE_KEEL: Bilge Keel is a piece of plate set
            perpendicular to a ship’s shell along her bilges for about
            one third of her length to reduce rolling.
        SHELL_BILGE_STRAKE: Bilge strake is the strake at the turn of
            bilge extending outward to a point where the side rises
            vertically.
        SHELL_BOTTOM_SHELL: The watertight shell plating of the bottom
            of the hull.
        SHELL_BULWARK_SHELL: Bulwark is the vertical plating immediately
            above the upper edge of the ship’s side surrounding the
            exposed deck(s).
        SHELL_INNER_BOTTOM_SHELL: The watertight shell plating of the
            hull inner bottom.
        SHELL_INNER_SIDE_SHELL: The watertight shell plating located at
            the inner side of the hull.
        SHELL_SUPERSTRUCTURE_SIDE: The watertight shell plating at the
            superstructure side.
        SUPERSTRUCTURE: Superstructure is a decked structure on the
            free-board deck extending for at least 92% of the breadth of
            the ship. Often named deck-house or wheelhouse.
        SUPERSTRUCTURE_DECKHOUSE_AFT: Superstructure/Wheelhouse aft.
        SUPERSTRUCTURE_DECKHOUSE_FRONT: Superstructure/Wheelhouse front.
        SUPERSTRUCTURE_DECKHOUSE_SIDE: Superstructure/Wheelhouse side.
        SUPERSTRUCTURE_DECKHOUSE_TOP: Superstructure/Wheelhouse top.
        SUPERSTRUCTURE_SIDE: Superstructure/Wheelhouse side.
        TRANSVERSAL: Transverse stiffening system.
        TRANSVERSAL_BULKHEAD: Bulkhead transverse stiffening system.
        TRANSVERSAL_BULKHEAD_ACCOMMODATION: Bulkhead transverse
            stiffening system in the accommodation area.
        TRANSVERSAL_BULKHEAD_AFT_PEAK: Bulkhead transverse stiffening
            system at aft peak.
        TRANSVERSAL_BULKHEAD_COLLISION: Transverse stiffening system in
            the collision bulkhead.
        TRANSVERSAL_BULKHEAD_CORRUGATED: Transverse stiffening system in
            the form of plate corrugations.
        TRANSVERSAL_BULKHEAD_LOWER_STOOL: The lower stool supporting
            structure of the transverse cargo hold and tank bulkheads.
        TRANSVERSAL_BULKHEAD_PARTIAL: A partial transverse bulkhead
            stiffening system.
        TRANSVERSAL_BULKHEAD_UPPER_STOOL: The upper stool supporting
            structure of the transverse cargo hold and tank bulkheads.
        TRANSVERSAL_BULKHEAD_WASH: Wash Bulkhead is a perforated or
            partial bulkhead in a tank.
        UNDEFINED_MISCELLANEOUS: Undefined structure function.
        VERTICAL: A vertical stiffening system.
        WEB_FRAME: A transverse stiffening system.
        WEB_FRAME_BILGE: A transverse stiffening system in the bilge
            area.
        WEB_FRAME_DECK_TRANSVERSE_FRAME: A transverse stiffening system
            of a deck.
        WEB_FRAME_FLOOR_FRAME: A transverse stiffening system of a
            floor.
        WEB_FRAME_GENERAL_WEB_FRAME: A transverse stiffening system.
        WEB_FRAME_HORIZONTAL: A transverse stiffening system.
        WEB_FRAME_VERTICAL: A transverse stiffening system part of a
            vertical structure.
        WEB_FRAME_MAIN_FRAME: A transverse stiffening system
            representing the main frame of the vessel.
        WEB_FRAME_TOPSIDE_TANK: A transverse stiffening system.
        WEB_FRAME_SIDE: A transverse stiffening system.
        WEB_FRAME_TWEEN_DECK_FRAME: Tween Decks is an abbreviation of
            between decks, placed between the upper deck and the tank
            top in the cargo holds.
    """

    BRACKET = "BRACKET"
    BRACKET_END_BRACKET = "BRACKET: End bracket"
    BRACKET_TRIPPING = "BRACKET: Tripping"
    CASING = "CASING"
    CASING_ENGINE_ROOM = "CASING: Engine room"
    DECK = "DECK"
    DECK_ACCOMMODATION_DECK = "DECK: Accommodation deck"
    DECK_CARGO_DECK = "DECK: Cargo deck"
    DECK_CROSS_DECK = "DECK: Cross deck"
    DECK_CROSS_TIES = "DECK: Cross ties"
    DECK_FLOOR = "DECK: Floor"
    DECK_WEATHER_DECK = "DECK: Weather deck"
    DECK_FORECASTLE_DECK = "DECK: Forecastle deck"
    DECK_FREEBOARD_DECK = "DECK: Freeboard deck"
    DECK_GIRDER = "DECK: Girder"
    DECK_INNER_BOTTOM_DECK = "DECK: Inner bottom deck"
    DECK_PLATFORM_DECK = "DECK: Platform deck"
    DECK_POOP_DECK = "DECK: Poop deck"
    DECK_STRENGTH_DECK = "DECK: Strength deck"
    DECK_SUPERSTRUCTURE_DECK = "DECK: Superstructure deck"
    DECK_TRUNK_DECK = "DECK: Trunk deck"
    DECK_TWEEN_DECK = "DECK: Tween deck"
    DECK_WHEELHOUSE_DECK = "DECK: Wheelhouse deck"
    FOUNDATION = "FOUNDATION"
    FOUNDATION_ENGINE = "FOUNDATION: Engine"
    HATCHWAY_COAMING = "HATCHWAY_COAMING"
    HATCHWAY_COAMING_END_COAMING = "HATCHWAY_COAMING: End coaming"
    HATCHWAY_COAMING_SIDE_COAMING = "HATCHWAY_COAMING: Side coaming"
    HATCH_COVER = "HATCH_COVER"
    HATCH_COVER_HATCH_TOP = "HATCH_COVER: Hatch top"
    LONGITUDINAL = "LONGITUDINAL"
    LONGITUDINAL_BULKHEAD = "LONGITUDINAL: Bulkhead"
    LONGITUDINAL_CENTERLINE_BULKHEAD = "LONGITUDINAL: Centerline bulkhead"
    LONGITUDINAL_GIRDER = "LONGITUDINAL: Girder"
    LONGITUDINAL_CENTERLINE_GIRDER = "LONGITUDINAL: Centerline girder"
    LONGITUDINAL_CENTERLINE_SIDE_GIRDER = (
        "LONGITUDINAL: Centerline side girder"
    )
    LONGITUDINAL_DOUBLE_BOTTOM = "LONGITUDINAL: Double bottom"
    LONGITUDINAL_TOP_TANK = "LONGITUDINAL: Top tank"
    LONGITUDINAL_HOPPER_SIDE_LOWER = "LONGITUDINAL: Hopper side lower"
    LONGITUDINAL_HOPPER_SIDE_UPPER = "LONGITUDINAL: Hopper side upper"
    LONGITUDINAL_INNER_BOTTOM = "LONGITUDINAL: Inner bottom"
    LONGITUDINAL_LOWER_STOOL_BOTTOM_PLATE = (
        "LONGITUDINAL: Lower stool bottom plate"
    )
    LONGITUDINAL_LOWER_STOOL_TOP_PLATE = "LONGITUDINAL: Lower stool top plate"
    LONGITUDINAL_LOWER_STOOL = "LONGITUDINAL: Lower stool"
    LONGITUDINAL_SIDE_GIRDER = "LONGITUDINAL: Side girder"
    LONGITUDINAL_STRINGER = "LONGITUDINAL: Stringer"
    LONGITUDINAL_SIDE_STRINGER = "LONGITUDINAL: Side stringer"
    LONGITUDINAL_SKEG = "LONGITUDINAL: Skeg"
    LONGITUDINAL_UPPER_STOOL = "LONGITUDINAL: Upper stool"
    LONGITUDINAL_WASH_BULKHEAD = "LONGITUDINAL: Wash bulkhead"
    PLATING_LUG = "PLATING: Lug"
    PLATING_GUSSET = "PLATING: Gusset"
    PLATING_SHEDDER = "PLATING: Shedder"
    SHEER_STRAKE = "SHEER_STRAKE"
    SHELL = "SHELL"
    SHELL_BILGE_KEEL = "SHELL: Bilge keel"
    SHELL_BILGE_STRAKE = "SHELL: Bilge strake"
    SHELL_BOTTOM_SHELL = "SHELL: Bottom shell"
    SHELL_BULWARK_SHELL = "SHELL: Bulwark shell"
    SHELL_INNER_BOTTOM_SHELL = "SHELL: Inner bottom shell"
    SHELL_INNER_SIDE_SHELL = "SHELL: Inner side shell"
    SHELL_SUPERSTRUCTURE_SIDE = "SHELL: Superstructure side"
    SUPERSTRUCTURE = "SUPERSTRUCTURE"
    SUPERSTRUCTURE_DECKHOUSE_AFT = "SUPERSTRUCTURE: Deckhouse aft"
    SUPERSTRUCTURE_DECKHOUSE_FRONT = "SUPERSTRUCTURE: Deckhouse front"
    SUPERSTRUCTURE_DECKHOUSE_SIDE = "SUPERSTRUCTURE: Deckhouse side"
    SUPERSTRUCTURE_DECKHOUSE_TOP = "SUPERSTRUCTURE: Deckhouse top"
    SUPERSTRUCTURE_SIDE = "SUPERSTRUCTURE: Side"
    TRANSVERSAL = "TRANSVERSAL"
    TRANSVERSAL_BULKHEAD = "TRANSVERSAL_BULKHEAD"
    TRANSVERSAL_BULKHEAD_ACCOMMODATION = "TRANSVERSAL_BULKHEAD: Accommodation"
    TRANSVERSAL_BULKHEAD_AFT_PEAK = "TRANSVERSAL_BULKHEAD: Aft peak"
    TRANSVERSAL_BULKHEAD_COLLISION = "TRANSVERSAL_BULKHEAD: Collision"
    TRANSVERSAL_BULKHEAD_CORRUGATED = "TRANSVERSAL_BULKHEAD: Corrugated"
    TRANSVERSAL_BULKHEAD_LOWER_STOOL = "TRANSVERSAL_BULKHEAD: Lower stool"
    TRANSVERSAL_BULKHEAD_PARTIAL = "TRANSVERSAL_BULKHEAD: Partial"
    TRANSVERSAL_BULKHEAD_UPPER_STOOL = "TRANSVERSAL_BULKHEAD: Upper stool"
    TRANSVERSAL_BULKHEAD_WASH = "TRANSVERSAL_BULKHEAD: Wash"
    UNDEFINED_MISCELLANEOUS = "UNDEFINED: Miscellaneous"
    VERTICAL = "VERTICAL"
    WEB_FRAME = "WEB_FRAME"
    WEB_FRAME_BILGE = "WEB_FRAME: Bilge"
    WEB_FRAME_DECK_TRANSVERSE_FRAME = "WEB_FRAME: Deck transverse frame"
    WEB_FRAME_FLOOR_FRAME = "WEB_FRAME: Floor frame"
    WEB_FRAME_GENERAL_WEB_FRAME = "WEB_FRAME: General web-frame"
    WEB_FRAME_HORIZONTAL = "WEB_FRAME: Horizontal"
    WEB_FRAME_VERTICAL = "WEB_FRAME: Vertical"
    WEB_FRAME_MAIN_FRAME = "WEB_FRAME: Main frame"
    WEB_FRAME_TOPSIDE_TANK = "WEB_FRAME: Topside tank"
    WEB_FRAME_SIDE = "WEB_FRAME: Side"
    WEB_FRAME_TWEEN_DECK_FRAME = "WEB_FRAME: Tween deck frame"


class GeometryFormatValue(Enum):
    """
    Attributes:
        GLB: glTF binary file representing the detailed geometry of a
            structural part (Bracket, Stiffener, Pillar, Plate).
            Introduced in 3.3.0.
        IGS: IGES file representing the detailed geometry of a
            structural part (Bracket, Stiffener, Pillar, Plate).
        JT: OpenJT file representing the detailed geometry of a
            structural part (Bracket, Stiffener, Pillar, Plate).
        STP: STEP file representing the detailed geometry of a
            structural part (Bracket, Stiffener, Pillar, Plate). This is
            the default format.
    """

    GLB = ".glb"
    IGS = ".igs"
    JT = ".jt"
    STP = ".stp"


class GradeValue(Enum):
    """
    Attributes:
        A: Mild steel.
        B: Mild steel.
        D: Mild steel.
        AH: High Tensile steel.
        DH: High strength steel.
        EH: High strength steel.
    """

    A = "A"
    B = "B"
    D = "D"
    AH = "AH"
    DH = "DH"
    EH = "EH"


class LiquidCargoTypeValue(Enum):
    """
    Attributes:
        ALCOHOL: The cargo is alcohol.
        AMMONIA: The cargo is ammonia.
        ASPHALT: The cargo is asphalt.
        AVIATION_OIL: The cargo is aviation oil.
        CAUSTIC_SODA: The cargo is caustic soda.
        CEMENT: The cargo is liquid cement.
        CHEMICAL: The cargo is a liquid chemical.
        CRUDE_OIL: The cargo is crude oil.
        EDIBLE_OIL: The cargo is edible oil.
        FUEL_OIL: The cargo is fuel oil.
        FRESH_WATER: The cargo is fresh water.
        HYDROCHLORIC_ACID: The cargo is hydrochloric acid.
        HYDROCHLORIDE_ACID: DEPRECATED since 3.3.0: misspelling of
            "hydrochloric acid". Retained for backward compatibility;
            use "hydrochloric acid".
        LUBRICATING_OIL: The cargo is lubrication oil.
        METHANOL: The cargo is methanol.
        MOLASSES: The cargo is molasses.
        PRODUCT_OIL: The cargo is product oil.
        SALT_WATER: The cargo is salt water.
        SULLAGE: The cargo is sullage.
        SLUDGE: The cargo is sludge.
        SULPHUR: The cargo is sulphur.
        VEGETABLE_OIL: The cargo is vegetable oil.
        WATER_BALLAST: The cargo is water ballast.
        WINE: The cargo is wine.
        UNSPECIFIED: The cargo is of an unspecified type.
    """

    ALCOHOL = "alcohol"
    AMMONIA = "ammonia"
    ASPHALT = "asphalt"
    AVIATION_OIL = "aviation oil"
    CAUSTIC_SODA = "caustic soda"
    CEMENT = "cement"
    CHEMICAL = "chemical"
    CRUDE_OIL = "crude oil"
    EDIBLE_OIL = "edible oil"
    FUEL_OIL = "fuel oil"
    FRESH_WATER = "fresh water"
    HYDROCHLORIC_ACID = "hydrochloric acid"
    HYDROCHLORIDE_ACID = "hydrochloride acid"
    LUBRICATING_OIL = "lubricating oil"
    METHANOL = "methanol"
    MOLASSES = "molasses"
    PRODUCT_OIL = "product oil"
    SALT_WATER = "salt water"
    SULLAGE = "sullage"
    SLUDGE = "sludge"
    SULPHUR = "sulphur"
    VEGETABLE_OIL = "vegetable oil"
    WATER_BALLAST = "water ballast"
    WINE = "wine"
    UNSPECIFIED = "unspecified"


class ManufactureValue(Enum):
    ROLLED = "Rolled"
    WELDED = "Welded"


class OrientationRuleValue(Enum):
    """
    Attributes:
        X_PLANE: The stiffener is mounted with the WebDirection normal
            to the global YZ-Plane. The Inclination WebDirection
            determines if the stiffener is mounted in the positive or
            negative direction. The Inclination FlangeDirection gives
            the flange orientation and the web material side.
        Y_PLANE: The stiffener is mounted with the WebDirection normal
            to the global XZ-Plane. The Inclination WebDirection
            determines if the stiffener is mounted in the positive or
            negative direction. The Inclination FlangeDirection gives
            the flange orientation and the web material side.
        Z_PLANE: The stiffener is mounted with the WebDirection normal
            to the global XY-Plane. The Inclination WebDirection
            determines if the stiffener is mounted in the positive or
            negative direction. The Inclination FlangeDirection gives
            the flange orientation and the web material side.
        INCLINED: The Inclination determines both the exact web
            direction, flange orientation and the web material side.
        TWISTED: The stiffener is mounted with the WebDirection
            “Twisted” along the trace line. The Inclinations give the
            twist orientation vector along the length of the stiffener.
            It is assumed that the twist varies linearly along the
            length of the stiffener's trace-line between inclinations.
        NORMAL: The stiffener is mounted with the WebDirection normal to
            the mounting plane. The Inclination WebDirection determines
            if the stiffener is mounted in the positive or negative
            direction. The Inclination FlangeDirection gives the flange
            orientation and the web material side.
    """

    X_PLANE = "X-plane"
    Y_PLANE = "Y-plane"
    Z_PLANE = "Z-plane"
    INCLINED = "Inclined"
    TWISTED = "Twisted"
    NORMAL = "Normal"


class PositionValue(Enum):
    """
    Attributes:
        NEAR_SIDE: The bracket is at the near side of a penetration.
        FAR_SIDE: The bracket is at the far side of a penetration.
    """

    NEAR_SIDE = "Near side"
    FAR_SIDE = "Far side"


class RefTypeValue(Enum):
    """
    Allowable OCX types which can be referenced using the ocxItemPtr.

    Attributes:
        OCX_PANEL: A reference to an instantiated structure composition
            of type Panel.
        OCX_PLATE: A reference to an instantiated structure part of type
            Plate.
        OCX_SEAM: A reference to an instantiated structure composition
            of type Seam.
        OCX_BRACKET: A reference to an instantiated structure part of
            type Bracket.
        OCX_STIFFENER: A reference to an instantiated structure part of
            type Stiffener.
        OCX_PILLAR: A reference to an instantiated structure part of
            type Pillar.
        OCX_CONNECTION_CONFIGURATION: A reference to an instantiated
            stiffener configuration.
        OCX_HOLE2_D: A reference to a catalogue 2D hole shape.
        OCX_MATERIAL: A reference to a catalogue material. DEPRECATED
            since 3.3.0, use ocx:MetallicMaterial. Will be removed in
            4.0.0.
        OCX_METALLIC_MATERIAL: A reference to a catalogue metallic
            material (Steel or Aluminium).
        OCX_BAR_SECTION: A reference to a catalogue bar section.
        OCX_CATALOGUE_BRACKET: A reference to a catalogue bracket.
            Introduced in 3.3.0.
        OCX_CELL: A reference to an instantiated compartment cell.
        OCX_VESSEL: A reference to the vessel instance.
        OCX_FREE_EDGE_CURVE3_D: A reference to an instantiated free edge
            geometry.
        OCX_SURFACE: A reference to an instantiated surface.
        OCX_SURFACE_COLLECTION: A reference to an instantiated surface
            collection.
        OCX_END_CUT: A reference to a stiffener end cut.
        OCX_OCCURRENCE_GROUP: A reference to an occurrence group in a
            design view.
        OCX_EDGE_REINFORCEMENT: A reference to an edge reinforcement.
        OCX_HOLE2_DCONTOUR: A reference to a hole/cut-out contour.
        OCX_REFERENCE_PLANE:
    """

    OCX_PANEL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Panel"
    )
    OCX_PLATE = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Plate"
    )
    OCX_SEAM = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Seam"
    )
    OCX_BRACKET = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Bracket"
    )
    OCX_STIFFENER = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Stiffener"
    )
    OCX_PILLAR = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Pillar"
    )
    OCX_CONNECTION_CONFIGURATION = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}ConnectionConfiguration"
    )
    OCX_HOLE2_D = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Hole2D"
    )
    OCX_MATERIAL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Material"
    )
    OCX_METALLIC_MATERIAL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}MetallicMaterial"
    )
    OCX_BAR_SECTION = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}BarSection"
    )
    OCX_CATALOGUE_BRACKET = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}CatalogueBracket"
    )
    OCX_CELL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Cell"
    )
    OCX_VESSEL = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Vessel"
    )
    OCX_FREE_EDGE_CURVE3_D = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}FreeEdgeCurve3D"
    )
    OCX_SURFACE = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Surface"
    )
    OCX_SURFACE_COLLECTION = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}SurfaceCollection"
    )
    OCX_END_CUT = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}EndCut"
    )
    OCX_OCCURRENCE_GROUP = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}OccurrenceGroup"
    )
    OCX_EDGE_REINFORCEMENT = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}EdgeReinforcement"
    )
    OCX_HOLE2_DCONTOUR = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}Hole2DContour"
    )
    OCX_REFERENCE_PLANE = QName(
        "{https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd}ReferencePlane"
    )


class ReinforcementTypeValue(Enum):
    """
    Attributes:
        FLANGED: The bracket edge has a flanged stiffening with a bend
            radius.
        FACE_PLATE: The bracket edge has a faceplate.
        BUCKLING_STIFFENER: The bracket edge has a buckling stiffener.
    """

    FLANGED = "Flanged"
    FACE_PLATE = "FacePlate"
    BUCKLING_STIFFENER = "BucklingStiffener"


class SlotTypeValue(Enum):
    """
    Attributes:
        SLIT: A slot opening of Slit type is where the stiffener is
            directly welded to the penetrating plate on both sides of
            the web. No lug plates shall be fitted.
        OPEN: A slot opening of Open type is where the stiffener has no
            directly welded connection to the penetrating plate on
            either side of the web. The connection to the PSM must be
            ensured by fitting lug plate(s).
        DIRECT: A slot opening of Direct type is where the stiffener has
            one directly welded connection to the penetrating plate on
            either side of the web. An additional lug plate may also be
            fitted to the stiffener on the opposite side.
    """

    SLIT = "Slit"
    OPEN = "Open"
    DIRECT = "Direct"


class TightnessValue(Enum):
    """
    Attributes:
        NON_TIGHT: The panel or plate is not watertight.
        WATER_TIGHT: The panel or plate is watertight.
        GAS_TIGHT: The panel or plate is gastight, but not watertight.
        UNDEFINED: The panel or plate has no tightness defined.
    """

    NON_TIGHT = "NonTight"
    WATER_TIGHT = "WaterTight"
    GAS_TIGHT = "GasTight"
    UNDEFINED = "Undefined"


class UnitCargoTypeValue(Enum):
    """
    Attributes:
        AIRCRAFT: The unit cargo is aircraft.
        BOAT: The unit cargo is boat.
        CABLE: The unit cargo is cable.
        CONTAINER: The unit cargo is container.
        DRUMS: The unit cargo is drums.
        LIVESTOCK: The unit cargo is livestock.
        PALLET: The unit cargo is pallet.
        TRAILER: The unit cargo is trailer.
        VEHICLE: The unit cargo is vehicle.
        UNSPECIFIED: The unit cargo is of unspecified type.
    """

    AIRCRAFT = "aircraft"
    BOAT = "boat"
    CABLE = "cable"
    CONTAINER = "container"
    DRUMS = "drums"
    LIVESTOCK = "livestock"
    PALLET = "pallet"
    TRAILER = "trailer"
    VEHICLE = "vehicle"
    UNSPECIFIED = "unspecified"


@dataclass(slots=True, kw_only=True)
class AmountOfSubstanceType:
    """
    Type of the quantity amount of substance.

    Attributes:
        symbol: Symbol of the quantity amount of substance.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="N",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class ElectricCurrentType:
    """
    Type of the quantity electric current.

    Attributes:
        symbol: Symbol of the quantity electric current.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="I",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


class EnumeratedRootUnitTypePrefix(Enum):
    """
    Attributes:
        Y: yotta: septillion
        Z: zetta: sextillion
        E: exa: quintillion
        P: peta: quadrillion
        T: tera: trillion
        G: giga: billion
        M: mega: million
        K: kilo: thousand
        H: hecto: hundred
        DA: deka: ten
        D: deci: tenth
        C: centi: hundredth
        M_1: milli: thousandth
        U: micro: millonth
        N: nano: billonth
        P_1: pico: trillionth
        F: femto: quadrillionth
        A: atto: quintillionth
        Z_1: zepto: sextillionth:
        Y_1: yocto: septillionth
        KI: kibi: kilobinary
        MI: mebi: magabinary
        GI: gibi: gigabinary
        TI: tebi: terabinary
        ZI: pebi: petabinary
        EI: exbi: exabinary
        YI: yobi: yottabinary
    """

    Y = "Y"
    Z = "Z"
    E = "E"
    P = "P"
    T = "T"
    G = "G"
    M = "M"
    K = "k"
    H = "h"
    DA = "da"
    D = "d"
    C = "c"
    M_1 = "m"
    U = "u"
    N = "n"
    P_1 = "p"
    F = "f"
    A = "a"
    Z_1 = "z"
    Y_1 = "y"
    KI = "Ki"
    MI = "Mi"
    GI = "Gi"
    TI = "Ti"
    ZI = "Zi"
    EI = "Ei"
    YI = "Yi"


class EnumeratedRootUnitTypeUnit(Enum):
    """
    Attributes:
        METER: The base unit of length in the International System of
            Units (SI).
        GRAM: The base unit of mass in the SI system, defined as one-
            thousandth of a kilogram.
        SECOND: The base unit of time in the SI system.
        AMPERE: The base unit of electric current in the SI system.
        KELVIN: The base unit of thermodynamic temperature in the SI
            system.
        MOLE: The base unit of amount of substance in the SI system.
        CANDELA: The base unit of luminous intensity in the SI system.
        RADIAN: The derived SI unit of angular measure, equal to the
            angle subtended at the center of a circle by an arc whose
            length is equal to the circle’s radius.
        STERADIAN: The SI unit of solid angle measure.
        HERTZ: The SI unit of frequency, defined as one cycle per
            second.
        NEWTON: The SI unit of force, defined as the force required to
            accelerate a one-kilogram mass by one meter per second
            squared.
        PASCAL: The SI unit of pressure, defined as one newton per
            square meter.
        JOULE: The SI unit of energy, defined as one newton-meter.
        WATT: The SI unit of power, defined as one joule per second.
        COULOMB: The coulomb (C) is the SI unit of electric charge,
            defined as the amount of charge transported by a constant
            current of one ampere in one second.
        VOLT: The volt (V) is the SI unit of electric potential and
            electromotive force, defined as the potential difference
            across a conductor when a current of one ampere dissipates
            one watt of power.
        FARAD: The farad (F) is the SI unit of electrical capacitance,
            defined as the ability of a capacitor to store one coulomb
            of charge with a potential difference of one volt.
        OHM: The ohm (Ω) is the SI unit of electrical resistance,
            defined as the resistance between two points of a conductor
            when a voltage of one volt produces a current of one ampere.
        SIEMENS: The siemens (S) is the SI unit of electrical
            conductance, defined as the reciprocal of resistance in
            ohms.
        WEBER: The weber (Wb) is the SI unit of magnetic flux, defined
            as the flux that produces an electromotive force of one volt
            in a circuit with one turn when reduced to zero at a uniform
            rate in one second.
        TESLA: The tesla (T) is the SI unit of magnetic flux density,
            defined as one weber per square meter.
        HENRY: The henry (H) is the SI unit of inductance, defined as
            the inductance of a closed circuit in which an electromotive
            force of one volt is induced when the current changes at a
            rate of one ampere per second.
        DEGREE_CELSIUS: The degree Celsius (°C) is a unit of
            temperature, defined relative to the Kelvin scale, where 0°C
            corresponds to 273.15 K.
        LUMEN: The lumen (lm) is the SI unit of luminous flux, defined
            as the total quantity of visible light emitted by a source
            per unit time.
        LUX: The lux (lx) is the SI unit of illuminance, defined as one
            lumen per square meter.
        KATAL: The katal (kat) is the SI unit of catalytic activity,
            defined as the amount of enzyme activity that converts one
            mole of substrate per second.
        BECQUEREL: The becquerel (Bq) is the SI unit of radioactivity,
            defined as one disintegration per second.
        GRAY: The gray (Gy) is the SI unit of absorbed radiation dose,
            defined as the absorption of one joule of radiation energy
            per kilogram of matter.
        SIEVERT: The sievert (Sv) is the SI unit of equivalent radiation
            dose, used to measure the biological effects of radiation.
        MINUTE: A minute (min) is a unit of time equal to 60 seconds.
        HOUR: An hour (h) is a unit of time equal to 60 minutes or 3600
            seconds.
        DAY: A day (d) is a unit of time equal to 24 hours.
        ARC_DEGREE: An arc degree (°) is a unit of angular measurement,
            equal to 1/360th of a full rotation.
        ARC_MINUTE: An arc minute (′) is a unit of angular measurement,
            equal to 1/60th of a degree.
        ARC_SECOND: An arc second (″) is a unit of angular measurement,
            equal to 1/60th of an arc minute.
        LITER:
        METRIC_TON:
        ELECTRONVOLT:
        UNIFIED_ATOMIC_MASS_UNIT:
        ASTRONOMICAL_UNIT:
        ATOMIC_UNIT_OF_1ST_HYPERPOLARIZABLITY:
        ATOMIC_UNIT_OF_2ND_HYPERPOLARIZABLITY:
        ATOMIC_UNIT_OF_ACTION:
        ATOMIC_UNIT_OF_CHARGE:
        ATOMIC_UNIT_OF_CHARGE_DENSITY:
        ATOMIC_UNIT_OF_CURRENT:
        ATOMIC_UNIT_OF_ELECTRIC_DIPOLE_MOMENT:
        ATOMIC_UNIT_OF_ELECTRIC_FIELD:
        ATOMIC_UNIT_OF_ELECTRIC_FIELD_GRADIENT:
        ATOMIC_UNIT_OF_ELECTRIC_POLARIZABLITY:
        ATOMIC_UNIT_OF_ELECTRIC_POTENTIAL:
        ATOMIC_UNIT_OF_ELECTRIC_QUADRUPOLE_MOMENT:
        ATOMIC_UNIT_OF_ENERGY:
        ATOMIC_UNIT_OF_FORCE:
        ATOMIC_UNIT_OF_LENGTH:
        ATOMIC_UNIT_OF_MAGNETIC_DIPOLE_MOMENT:
        ATOMIC_UNIT_OF_MAGNETIC_FLUX_DENSITY:
        ATOMIC_UNIT_OF_MAGNETIZABILITY:
        ATOMIC_UNIT_OF_MASS:
        ATOMIC_UNIT_OF_MOMENTUM:
        ATOMIC_UNIT_OF_PERMITTIVITY:
        ATOMIC_UNIT_OF_TIME:
        ATOMIC_UNIT_OF_VELOCITY:
        NATURAL_UNIT_OF_ACTION:
        NATURAL_UNIT_OF_ACTION_IN_E_V_S:
        NATURAL_UNIT_OF_ENERGY:
        NATURAL_UNIT_OF_ENERGY_IN_ME_V:
        NATURAL_UNIT_OF_LENGTH:
        NATURAL_UNIT_OF_MASS:
        NATURAL_UNIT_OF_MOMENTUM:
        NATURAL_UNIT_OF_MOMENTUM_IN_ME_V_PER_C:
        NATURAL_UNIT_OF_TIME:
        NATURAL_UNIT_OF_VELOCITY:
        NAUTICAL_MILE:
        KNOT:
        ANGSTROM:
        ARE:
        HECTARE:
        BARN:
        BAR:
        GAL:
        CURIE:
        ROENTGEN:
        RAD:
        REM:
        ERG:
        DYNE:
        BARYE:
        POISE:
        RHE:
        STOKES:
        DARCY:
        KAYSER:
        LAMBERT:
        PHOT:
        THERMO_CALORIE:
        TABLE_CALORIE:
        DEBYE:
        ABAMPERE:
        ABCOULOMB:
        ABFARAD:
        ABHENRY:
        ABOHM:
        ABMHO:
        ABVOLT:
        ABWATT:
        MAXWELL:
        GAUSS:
        GILBERT:
        OERSTED:
        STILB:
        STATAMPERE:
        STATCOULOMB:
        STATFARAD:
        STATHENRY:
        STATOHM:
        STATMHO:
        STATVOLT:
        STATWATT:
        STATWEBER:
        STATTESLA:
        LONG_TON:
        SHORT_TON:
        GROSS_HUNDREDWEIGHT:
        HUNDREDWEIGHT:
        POUND:
        OUNCE:
        DRAM:
        TROY_POUND:
        TROY_OUNCE:
        PENNYWEIGHT:
        APOTHECARIES_DRAM:
        SCRUPLE:
        GRAIN:
        SLUG:
        POUND_FORCE:
        POUNDAL:
        KIP:
        TON_FORCE:
        KILOGRAM_FORCE:
        INCH:
        FOOT:
        YARD:
        MILE:
        US_SURVEY_INCH:
        US_SURVEY_FOOT:
        US_SURVEY_YARD:
        US_SURVEY_FATHOM:
        US_SURVEY_ROD:
        US_SURVEY_CHAIN:
        US_SURVEY_LINK:
        US_SURVEY_FURLONG:
        US_SURVEY_MILE:
        US_ACRE:
        IMPERIAL_GALLON:
        IMPERIAL_QUART:
        IMPERIAL_PINT:
        IMPERIAL_GILL:
        IMPERIAL_OUNCE:
        US_GALLON:
        US_QUART:
        US_PINT:
        US_CUP:
        US_FILL:
        US_FLUID_OUNCE:
        US_FLUID_DRAM:
        US_MINIM:
        US_TABLESPOON:
        US_TEASPOON:
        US_BUSHEL:
        US_PECK:
        US_DRY_QUART:
        US_DRY_PINT:
        THERMO_KG_CALORIE:
        TABLE_KG_CALORIE:
        US_LABEL_TEASPOON:
        US_LABEL_TABLESPOON:
        US_LABEL_CUP:
        US_LABEL_FLUID_OUNCE:
        US_LABEL_OUNCE:
        HORSEPOWER:
        ELECTRIC_HORSEPOWER:
        BOILER_HORSEPOWER:
        METRIC_HORSEPOWER:
        WATER_HORSEPOWER:
        UK_HORSEPOWER:
        DEGREE_FAHRENHEIT:
        DEGREE_RANKINE:
        TORR:
        STANDARD_ATMOSPHERE:
        TECHNICAL_ATMOSPHERE:
        MM_HG:
        CM_HG:
        VALUE_0_C_CM_HG:
        IN_HG:
        VALUE_32_F_IN_HG:
        VALUE_60_F_IN_HG:
        FT_HG:
        MM_WATER:
        CM_WATER:
        VALUE_4_C_CM_WATER:
        IN_WATER:
        VALUE_39_F_IN_WATER:
        VALUE_60_F_IN_WATER:
        FT_WATER:
        VALUE_39_F_FT_WATER:
        LIGHT_YEAR:
        PARSEC:
        PRINTERS_PICA:
        COMPUTER_PICA:
        PRINTERS_POINT:
        COMPUTER_POINT:
        THERMO_BTU:
        TABLE_BTU:
        MEAN_BTU:
        VALUE_39_F_BTU:
        VALUE_59_F_BTU:
        VALUE_60_F_BTU:
        TONS_OF_TNT:
        EC_THERM:
        US_THERM:
        YEAR_365:
        TROPICAL_YEAR:
        SIDEREAL_YEAR:
        SIDEREAL_DAY:
        SIDEREAL_HOUR:
        SIDEREAL_MINUTE:
        SIDEREAL_SECOND:
        SHAKE:
        DENIER:
        TEX:
        GON: A unit of angular measure where one full rotation is
            divided into 400 gons, commonly used in surveying.
        NATO_MIL: A unit of angular measure used in military
            applications, where 1 NATO mil equals 1/6400 of a circle.
        POUND_MOLE: A unit of amount of substance in which the quantity
            is expressed in pounds rather than grams per mole.
        TON_REFRIGERATION: A unit of power used in refrigeration and air
            conditioning, defined as the rate of heat transfer needed to
            freeze 1 short ton (2,000 lb) of water at 32°F in 24 hours.
        CIRCULAR_MIL: A unit of area used in electrical engineering to
            represent wire cross-sectional area, equal to the area of a
            circle with a diameter of one mil (1/1000 inch).
        BEL: A logarithmic unit used to measure ratios, primarily in
            acoustics and electronics; 1 bel equals 10 decibels.
        NEPER: A logarithmic unit used to express ratios, mainly in
            signal processing and acoustics, based on natural
            logarithms.
        P_H: A unitless measure of acidity or alkalinity of a solution,
            defined as the negative logarithm of the hydrogen ion
            concentration.
        PETRO_BARREL: A unit of volume used for crude oil and petroleum
            products, equal to 42 US gallons (approximately 159 liters).
        FOOTLAMBERT: A unit of luminance, defined as 1/π candela per
            square foot.
        FOOTCANDLE: A unit of illuminance, representing the amount of
            light that falls on a surface one foot away from a standard
            candle source.
        CARAT: A unit of mass used for gemstones, equivalent to 200
            milligrams.
    """

    METER = "meter"
    GRAM = "gram"
    SECOND = "second"
    AMPERE = "ampere"
    KELVIN = "kelvin"
    MOLE = "mole"
    CANDELA = "candela"
    RADIAN = "radian"
    STERADIAN = "steradian"
    HERTZ = "hertz"
    NEWTON = "newton"
    PASCAL = "pascal"
    JOULE = "joule"
    WATT = "watt"
    COULOMB = "coulomb"
    VOLT = "volt"
    FARAD = "farad"
    OHM = "ohm"
    SIEMENS = "siemens"
    WEBER = "weber"
    TESLA = "tesla"
    HENRY = "henry"
    DEGREE_CELSIUS = "degree_Celsius"
    LUMEN = "lumen"
    LUX = "lux"
    KATAL = "katal"
    BECQUEREL = "becquerel"
    GRAY = "gray"
    SIEVERT = "sievert"
    MINUTE = "minute"
    HOUR = "hour"
    DAY = "day"
    ARC_DEGREE = "arc_degree"
    ARC_MINUTE = "arc_minute"
    ARC_SECOND = "arc_second"
    LITER = "liter"
    METRIC_TON = "metric_ton"
    ELECTRONVOLT = "electronvolt"
    UNIFIED_ATOMIC_MASS_UNIT = "unified_atomic_mass_unit"
    ASTRONOMICAL_UNIT = "astronomical_unit"
    ATOMIC_UNIT_OF_1ST_HYPERPOLARIZABLITY = (
        "atomic_unit_of_1st_hyperpolarizablity"
    )
    ATOMIC_UNIT_OF_2ND_HYPERPOLARIZABLITY = (
        "atomic_unit_of_2nd_hyperpolarizablity"
    )
    ATOMIC_UNIT_OF_ACTION = "atomic_unit_of_action"
    ATOMIC_UNIT_OF_CHARGE = "atomic_unit_of_charge"
    ATOMIC_UNIT_OF_CHARGE_DENSITY = "atomic_unit_of_charge_density"
    ATOMIC_UNIT_OF_CURRENT = "atomic_unit_of_current"
    ATOMIC_UNIT_OF_ELECTRIC_DIPOLE_MOMENT = (
        "atomic_unit_of_electric_dipole_moment"
    )
    ATOMIC_UNIT_OF_ELECTRIC_FIELD = "atomic_unit_of_electric_field"
    ATOMIC_UNIT_OF_ELECTRIC_FIELD_GRADIENT = (
        "atomic_unit_of_electric_field_gradient"
    )
    ATOMIC_UNIT_OF_ELECTRIC_POLARIZABLITY = (
        "atomic_unit_of_electric_polarizablity"
    )
    ATOMIC_UNIT_OF_ELECTRIC_POTENTIAL = "atomic_unit_of_electric_potential"
    ATOMIC_UNIT_OF_ELECTRIC_QUADRUPOLE_MOMENT = (
        "atomic_unit_of_electric_quadrupole_moment"
    )
    ATOMIC_UNIT_OF_ENERGY = "atomic_unit_of_energy"
    ATOMIC_UNIT_OF_FORCE = "atomic_unit_of_force"
    ATOMIC_UNIT_OF_LENGTH = "atomic_unit_of_length"
    ATOMIC_UNIT_OF_MAGNETIC_DIPOLE_MOMENT = (
        "atomic_unit_of_magnetic_dipole_moment"
    )
    ATOMIC_UNIT_OF_MAGNETIC_FLUX_DENSITY = (
        "atomic_unit_of_magnetic_flux_density"
    )
    ATOMIC_UNIT_OF_MAGNETIZABILITY = "atomic_unit_of_magnetizability"
    ATOMIC_UNIT_OF_MASS = "atomic_unit_of_mass"
    ATOMIC_UNIT_OF_MOMENTUM = "atomic_unit_of_momentum"
    ATOMIC_UNIT_OF_PERMITTIVITY = "atomic_unit_of_permittivity"
    ATOMIC_UNIT_OF_TIME = "atomic_unit_of_time"
    ATOMIC_UNIT_OF_VELOCITY = "atomic_unit_of_velocity"
    NATURAL_UNIT_OF_ACTION = "natural_unit_of_action"
    NATURAL_UNIT_OF_ACTION_IN_E_V_S = "natural_unit_of_action_in_eV_s"
    NATURAL_UNIT_OF_ENERGY = "natural_unit_of_energy"
    NATURAL_UNIT_OF_ENERGY_IN_ME_V = "natural_unit_of_energy_in_MeV"
    NATURAL_UNIT_OF_LENGTH = "natural_unit_of_length"
    NATURAL_UNIT_OF_MASS = "natural_unit_of_mass"
    NATURAL_UNIT_OF_MOMENTUM = "natural_unit_of_momentum"
    NATURAL_UNIT_OF_MOMENTUM_IN_ME_V_PER_C = (
        "natural_unit_of_momentum_in_MeV_per_c"
    )
    NATURAL_UNIT_OF_TIME = "natural_unit_of_time"
    NATURAL_UNIT_OF_VELOCITY = "natural_unit_of_velocity"
    NAUTICAL_MILE = "nautical_mile"
    KNOT = "knot"
    ANGSTROM = "angstrom"
    ARE = "are"
    HECTARE = "hectare"
    BARN = "barn"
    BAR = "bar"
    GAL = "gal"
    CURIE = "curie"
    ROENTGEN = "roentgen"
    RAD = "rad"
    REM = "rem"
    ERG = "erg"
    DYNE = "dyne"
    BARYE = "barye"
    POISE = "poise"
    RHE = "rhe"
    STOKES = "stokes"
    DARCY = "darcy"
    KAYSER = "kayser"
    LAMBERT = "lambert"
    PHOT = "phot"
    THERMO_CALORIE = "thermo_calorie"
    TABLE_CALORIE = "table_calorie"
    DEBYE = "debye"
    ABAMPERE = "abampere"
    ABCOULOMB = "abcoulomb"
    ABFARAD = "abfarad"
    ABHENRY = "abhenry"
    ABOHM = "abohm"
    ABMHO = "abmho"
    ABVOLT = "abvolt"
    ABWATT = "abwatt"
    MAXWELL = "maxwell"
    GAUSS = "gauss"
    GILBERT = "gilbert"
    OERSTED = "oersted"
    STILB = "stilb"
    STATAMPERE = "statampere"
    STATCOULOMB = "statcoulomb"
    STATFARAD = "statfarad"
    STATHENRY = "stathenry"
    STATOHM = "statohm"
    STATMHO = "statmho"
    STATVOLT = "statvolt"
    STATWATT = "statwatt"
    STATWEBER = "statweber"
    STATTESLA = "stattesla"
    LONG_TON = "long_ton"
    SHORT_TON = "short_ton"
    GROSS_HUNDREDWEIGHT = "gross_hundredweight"
    HUNDREDWEIGHT = "hundredweight"
    POUND = "pound"
    OUNCE = "ounce"
    DRAM = "dram"
    TROY_POUND = "troy_pound"
    TROY_OUNCE = "troy_ounce"
    PENNYWEIGHT = "pennyweight"
    APOTHECARIES_DRAM = "apothecaries_dram"
    SCRUPLE = "scruple"
    GRAIN = "grain"
    SLUG = "slug"
    POUND_FORCE = "pound_force"
    POUNDAL = "poundal"
    KIP = "kip"
    TON_FORCE = "ton_force"
    KILOGRAM_FORCE = "kilogram_force"
    INCH = "inch"
    FOOT = "foot"
    YARD = "yard"
    MILE = "mile"
    US_SURVEY_INCH = "us_survey_inch"
    US_SURVEY_FOOT = "us_survey_foot"
    US_SURVEY_YARD = "us_survey_yard"
    US_SURVEY_FATHOM = "us_survey_fathom"
    US_SURVEY_ROD = "us_survey_rod"
    US_SURVEY_CHAIN = "us_survey_chain"
    US_SURVEY_LINK = "us_survey_link"
    US_SURVEY_FURLONG = "us_survey_furlong"
    US_SURVEY_MILE = "us_survey_mile"
    US_ACRE = "us_acre"
    IMPERIAL_GALLON = "imperial_gallon"
    IMPERIAL_QUART = "imperial_quart"
    IMPERIAL_PINT = "imperial_pint"
    IMPERIAL_GILL = "imperial_gill"
    IMPERIAL_OUNCE = "imperial_ounce"
    US_GALLON = "us_gallon"
    US_QUART = "us_quart"
    US_PINT = "us_pint"
    US_CUP = "us_cup"
    US_FILL = "us_fill"
    US_FLUID_OUNCE = "us_fluid_ounce"
    US_FLUID_DRAM = "us_fluid_dram"
    US_MINIM = "us_minim"
    US_TABLESPOON = "us_tablespoon"
    US_TEASPOON = "us_teaspoon"
    US_BUSHEL = "us_bushel"
    US_PECK = "us_peck"
    US_DRY_QUART = "us_dry_quart"
    US_DRY_PINT = "us_dry_pint"
    THERMO_KG_CALORIE = "thermo_kg_calorie"
    TABLE_KG_CALORIE = "table_kg_calorie"
    US_LABEL_TEASPOON = "us_label_teaspoon"
    US_LABEL_TABLESPOON = "us_label_tablespoon"
    US_LABEL_CUP = "us_label_cup"
    US_LABEL_FLUID_OUNCE = "us_label_fluid_ounce"
    US_LABEL_OUNCE = "us_label_ounce"
    HORSEPOWER = "horsepower"
    ELECTRIC_HORSEPOWER = "electric_horsepower"
    BOILER_HORSEPOWER = "boiler_horsepower"
    METRIC_HORSEPOWER = "metric_horsepower"
    WATER_HORSEPOWER = "water_horsepower"
    UK_HORSEPOWER = "uk_horsepower"
    DEGREE_FAHRENHEIT = "degree_Fahrenheit"
    DEGREE_RANKINE = "degree_Rankine"
    TORR = "torr"
    STANDARD_ATMOSPHERE = "standard_atmosphere"
    TECHNICAL_ATMOSPHERE = "technical_atmosphere"
    MM_HG = "mm_Hg"
    CM_HG = "cm_Hg"
    VALUE_0_C_CM_HG = "0C_cm_Hg"
    IN_HG = "in_Hg"
    VALUE_32_F_IN_HG = "32F_in_Hg"
    VALUE_60_F_IN_HG = "60F_in_Hg"
    FT_HG = "ft_Hg"
    MM_WATER = "mm_water"
    CM_WATER = "cm_water"
    VALUE_4_C_CM_WATER = "4C_cm_water"
    IN_WATER = "in_water"
    VALUE_39_F_IN_WATER = "39F_in_water"
    VALUE_60_F_IN_WATER = "60F_in_water"
    FT_WATER = "ft_water"
    VALUE_39_F_FT_WATER = "39F_ft_water"
    LIGHT_YEAR = "light_year"
    PARSEC = "parsec"
    PRINTERS_PICA = "printers_pica"
    COMPUTER_PICA = "computer_pica"
    PRINTERS_POINT = "printers_point"
    COMPUTER_POINT = "computer_point"
    THERMO_BTU = "thermo_btu"
    TABLE_BTU = "table_btu"
    MEAN_BTU = "mean_btu"
    VALUE_39_F_BTU = "39F_btu"
    VALUE_59_F_BTU = "59F_btu"
    VALUE_60_F_BTU = "60F_btu"
    TONS_OF_TNT = "tons_of_tnt"
    EC_THERM = "ec_therm"
    US_THERM = "us_therm"
    YEAR_365 = "year_365"
    TROPICAL_YEAR = "tropical_year"
    SIDEREAL_YEAR = "sidereal_year"
    SIDEREAL_DAY = "sidereal_day"
    SIDEREAL_HOUR = "sidereal_hour"
    SIDEREAL_MINUTE = "sidereal_minute"
    SIDEREAL_SECOND = "sidereal_second"
    SHAKE = "shake"
    DENIER = "denier"
    TEX = "tex"
    GON = "gon"
    NATO_MIL = "nato_mil"
    POUND_MOLE = "pound_mole"
    TON_REFRIGERATION = "ton_refrigeration"
    CIRCULAR_MIL = "circular_mil"
    BEL = "bel"
    NEPER = "neper"
    P_H = "pH"
    PETRO_BARREL = "petro_barrel"
    FOOTLAMBERT = "footlambert"
    FOOTCANDLE = "footcandle"
    CARAT = "carat"


@dataclass(slots=True, kw_only=True)
class LengthType:
    """
    Type of the quantity length.

    Attributes:
        symbol: Symbol of the quantity length.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="L",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class LuminousIntensityType:
    """
    Type of the quantity luminous intensity.

    Attributes:
        symbol: Symbol of the quantity luminous intensity.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="J",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class MassType:
    """
    Type of the quantity mass.

    Attributes:
        symbol: Symbol of the quantity mass.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="M",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class SymbolType:
    """
    Type for symbols.

    Used in units, quantities, and prefixes.

    Attributes:
        type_value: Type of symbol representation.  Examples include
            ASCII, unicode, HTML, and MathML.
        content:
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class ThermodynamicTemperatureType:
    """
    Type of the quantity thermodynamic temperature.

    Attributes:
        symbol: Symbol of the quantity thermodynamic temperature.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="Θ",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class TimeType:
    """
    Type of the quantity time.

    Attributes:
        symbol: Symbol of the quantity time.
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    symbol: str = field(
        init=False,
        default="T",
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class ApPos(QuantityT):
    """
    X Position of AP.
    """

    class Meta:
        name = "AP_Pos"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class AirPipeHeight(QuantityT):
    """
    The AirpipeHeight specifies the height from the baseline to the top of
    the air pipe, if any.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class AngleOfRepose(QuantityT):
    """
    The natural angle of repose specifies the angle naturally subtended
    with the horizontal by the upper surface of the conic pile, made by the
    bulk cargo when loaded into a hold by a chute using gravity alone.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class AngleTolerance(QuantityT):
    """
    Absolute angular tolerance measure used by the exporting application
    when defining geometry.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ApplicationRefT(ReferenceBaseT):
    class Meta:
        name = "ApplicationRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    external_ref: str = field(
        metadata={
            "name": "externalRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Area(QuantityT):
    """
    The bar section area.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ArmLengthU(QuantityT):
    """
    The length of the bracket in local U-direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ArmLengthV(QuantityT):
    """
    The length of the bracket in local V-direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Axis(Vector3DT):
    """
    Cylinder revolution axis direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BaseRadius(QuantityT):
    """
    The radius of the cone at the base.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BlockCoefficient(QuantityT):
    """
    The block coefficient Cb is the moulded block coefficient corresponding
    to the waterline at the scantling draught Ts, based on rule length L
    and moulded breadth B: $$C_b=\\frac{Moulded displacement [m^3] at
    scantling draught T_s}{LBT_s} $$ Where: * B : Greatest moulded breadth,
    in m, measured amidships at the scantling draught, Ts. * Ts : Scantling
    draught, in m, at which the strength requirements for the scantlings of
    the ship are met and represents the full load condition.

    The scantling draught is to be not less than that corresponding to the
    assigned free-board.(ref. IACS S2 Definition of Ship's Length L and of
    Block Coefficient Cb - S2.2 Block Coefficient $C_b$).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BuilderInformation(BuilderInformationT):
    """
    The organization that designs, builds, maintains, and repairs ships.

    This type contains information about the ship, which is specific in the
    context of the shipyard, in which it has been built.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbAngle(QuantityT):
    """
    The bulb angle.

    The opening angle of the bulb taken as the angle between the upper and
    lower bulb straight parts.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbBottomRadius(QuantityT):
    """
    The radius at the bottom of the web where the bulb is normally welded
    to a plate.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbInnerRadius(QuantityT):
    """
    The inner radius of the bulb taken as the radius between the web and
    the lower part of the bulb.

    Normally equal to the BulbOuterRadius.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbOuterRadius(QuantityT):
    """
    The radius of the bulb nose.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbTopRadius(QuantityT):
    """
    The radius at the top of the bulb taken as the radius between the web
    side and the bulb upper flange.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CarriagePressure(QuantityT):
    """
    The CarriagePressure specifies the required pressure of the compartment
    in which the cargo is to be carried.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CatalogueRefT(ReferenceBaseT):
    """
    Type definition.
    """

    class Meta:
        name = "CatalogueRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CellRefT(ReferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "CellRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_CELL,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class Center(Point3DT):
    """
    The centre position of a shape.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CenterOfGravity(Point3DT):
    """
    The centre of gravity (COG) of the parent object.

    The receiving application can use the value received from the authoring
    application to check that the object has been transferred correctly.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ClassNotation(ClassNotationT):
    """
    The notations given to the hull and machinery of the Ship by the
    classification society as a result of its approval activities during
    the design, manufacture and in-service maintenance of the ship (see ISO
    10303-218, section 4.2.35).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ConnectionConfigurationRefT(ReferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "ConnectionConfigurationRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_CONNECTION_CONFIGURATION,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class ConnectionLength(QuantityT):
    """
    The connection length of the direct connection between a stiffener and
    a primary supporting member.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ContourEnd(Point3DT):
    """
    The end point of the LimitedBy contour curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ContourMidPoint(Point3DT):
    """
    A mid-point on the contour boundary defined by an intersecting surface.

    The mid-point is needed to identify the correct contour segment if the
    intersection results in a closed contour.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ContourStart(Point3DT):
    """
    The start point of the LimitedBy contour curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ControlPointT(Point3DT):
    """
    Attributes:
        weight: The weight associated with the control point. The weight
            is 1.0 if not given (default).
    """

    class Meta:
        name = "ControlPoint_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    weight: float = field(
        default=1.0,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CopeHeight(QuantityT):
    """
    The height of the cope.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CopeLength(QuantityT):
    """
    The length of the cope. (The default is CopeLength=CopeRadius.).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CopeRadius(QuantityT):
    """
    The cope or heel radius.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CurveLength(QuantityT):
    """
    The curve length computed by the sending application.

    Used to verify geometry reconstruction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CustomPropertyT:
    """
    Type definition.

    Attributes:
        description:
        id:
        name: Property name.
        value:
        unit:
    """

    class Meta:
        name = "CustomProperty_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    description: None | Description = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    unit: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CutbackDistance(QuantityT):
    """
    Distance from stiffener logical end position to the start of the web
    cutback.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DeadWeight(QuantityT):
    """
    The weight of the passengers, crew, cargo, stores, ballast, fresh
    water, fuel oil, and other consumables being carried by a ship (see ISO
    10303-215, section 4.2.74).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DeepestEquilibriumWl(QuantityT):
    """
    Deepest equilibrium waterline in damaged condition.
    """

    class Meta:
        name = "DeepestEquilibriumWL"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Density(QuantityT):
    """
    The material density.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DesignSpeed(QuantityT):
    """
    The forward or service speed at which the ship is designed to operate
    (see ISO 10303-218, section 4.2.32.2).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Diameter(QuantityT):
    """
    Circle diameter.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Displacement(QuantityT):
    """
    The Radius displacement outside the original corner of the rectangle.

    If left out (or set to zero), the radius passes through the original
    corner of the rectangle.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DistanceAbove(QuantityT):
    """
    The distance of the lug above the plate (bottom of the slot opening).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DistanceBelow(QuantityT):
    """
    The distance below the lug plate to bottom of the slot.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DistanceToAp(QuantityT):
    """
    The offset of frame zero (#0) from the After Perpendicular (AP).

    The default is zero offset (#0 is located at AP).
    """

    class Meta:
        name = "DistanceToAP"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DistanceTolerance(QuantityT):
    """
    Absolute tolerance measure used by the exporting application when
    defining geometry.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EndCutRefT(ReferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "EndCutRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_END_CUT,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class EndPoint(Point3DT):
    """
    The end position of the segment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ExternalGeometryRefT:
    class Meta:
        name = "ExternalGeometryRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    external_ref: str = field(
        metadata={
            "name": "externalRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    geometry_format: GeometryFormatValue = field(
        init=False,
        default=GeometryFormatValue.STP,
        metadata={
            "name": "geometryFormat",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class FpPos(QuantityT):
    """
    X-Position of fwd. end of waterline for free-board length.
    """

    class Meta:
        name = "FP_Pos"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FilletRadius(QuantityT):
    """
    Corner fillet radius.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FillingHeight(QuantityT):
    """
    The FillingHeight specifies the maximum height for filling of the tank
    compartment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeCutBackAngle(QuantityT):
    """
    Cut angle of stiffener flange.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeDirection(Vector3DT):
    """
    Direction of the stiffener flange.

    Always required, also for symmetrical profiles, where it determines the
    web material side.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeNoseHeight(QuantityT):
    """
    Nose height of sniped stiffener flange.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeRenewalThickness(QuantityT):
    """
    The flange renewal thickness of the profile.

    Renewal thickness refers to the minimum allowable flange thickness,
    below which steel renewal must be carried out.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeThickness(QuantityT):
    """
    The thickness of the flange.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeWidth(QuantityT):
    """
    Section profile flange width.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FreeEdgeRadius(QuantityT):
    """
    The edge radius at the bracket free edge.

    Assumed to be straight if no radius value is provided.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FreeboardDeckHeight(QuantityT):
    """
    The height of free-board deck, D1.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FreeboardLength(QuantityT):
    """
    The free-board length of the Vessel, Lll.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class GuidreferenceBaseT(ReferenceBaseT):
    """
    Abstract base type for references with a mandatory GUIDRef.

    Restricts ReferenceBase_T by making GUIDRef required.
    """

    class Meta:
        name = "GUIDReferenceBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    guidref: str = field(
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        }
    )


@dataclass(slots=True, kw_only=True)
class Header(HeaderT):
    """
    The header information of an XML export.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HeavyBallastDraught(QuantityT):
    """
    The Vessel draught at heavy ballast, Thb.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Height(QuantityT):
    """
    The height of the parent element.

    For bar sections, the gross dimension of the box enclosing the profile.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class InertiaU(QuantityT):
    """
    Moment of inertia around NeutralAxisU.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class InertiaV(QuantityT):
    """
    Moment of inertia around NeutralAxisV.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class IntermediatePoint(Point3DT):
    """
    An intermediate point on the circular segment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class KnotVector(KnotVectorT):
    """
    The knot-vector is a list of m=n+p+1 knots where p is the polynomial
    basis degree and n is the number of control points.

    The knot vector consists of a non-decreasing sequence of values. Knot
    multiplicities can be included. A knot multiplicity means that a knot
    value can be repeated up to p+1 times.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LengthOfWaterline(QuantityT):
    """
    The length of the waterline at T, Lwl.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LowerRadius(QuantityT):
    """
    The lower radius of an opening or slot.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Lpp(QuantityT):
    """
    The length of the Vessel between perpendiculars, Lpp.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MajorAxis(Vector3DT):
    """
    Direction of ellipse major axis.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MajorDiameter(QuantityT):
    """
    The ellipse major diameter.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MinimumBallastDraught(QuantityT):
    """
    The minimum ballast draught amidships, in m: the lowest draught in any
    ballast condition in the loading manual, including both departure and
    arrival conditions.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MinorAxis(Vector3DT):
    """
    Definition of the ellipse minor axis direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MinorDiameter(QuantityT):
    """
    The ellipse minor diameter.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MouldedBreadth(QuantityT):
    """
    The moulded breadth of the Vessel, B.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MouldedCenterOfGravity(Point3DT):
    """
    The idealised moulded centre of gravity of the structure part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MouldedDepth(QuantityT):
    """
    The moulded depth of the Vessel, D.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MouldedDryWeight(QuantityT):
    """
    The idealised moulded dry weight of the structure part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NurbspropertiesT:
    """
    Type definition of a class defining the properties of the NURBS curve.

    Attributes:
        degree: B-spline degree p is the highest exponent used in the
            polynomial basis function. The B-spline order is always p+1.
            Defined as p = m - n - 1 if not given explicitly where m is
            the number of knots and n is the number of control points.
        num_ctrl_pts: Number of control points in the curve direction or
            the surface grid u or v direction.
        num_knots: numKnots: m=n+p+1 numbers, where p is the polynomial
            basis degree and n is the number of control points.
        form: The NURBS curve form (Open, Closed, or Periodic).
        is_rational: The default is non-rational basis functions
            (isRational=false). Rational refers to the underlying
            mathematical representation. This property allows NURBS to
            represent exact conics (such as parabolic curves, circles,
            and ellipses) in addition to free-form curves. To define
            conic curve types set isRational=true. DEPRECATED since
            3.3.0: the NURBS is rational when weights are given. Will be
            removed in 4.0.0.
    """

    class Meta:
        name = "NURBSProperties_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    degree: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    num_ctrl_pts: int = field(
        metadata={
            "name": "numCtrlPts",
            "type": "Attribute",
        }
    )
    num_knots: int = field(
        metadata={
            "name": "numKnots",
            "type": "Attribute",
        }
    )
    form: CurveFormEnum = field(
        default=CurveFormEnum.OPEN,
        metadata={
            "type": "Attribute",
        },
    )
    is_rational: bool = field(
        default=False,
        metadata={
            "name": "isRational",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class NetArea(QuantityT):
    """
    The net plate area computed by the sending application.

    The NetArea is the net area of the plate representing the actual plate
    contour and cut-outs removing material from the plate:
    NetArea*t*density = DryWeight.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NeutralAxisU(Vector3DT):
    """
    Position of the neutral axis parallel to the U axis measured from the
    foot point.

    The U axis is along the flange.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NeutralAxisV(Vector3DT):
    """
    Position of the neutral axis parallel to the V axis measured from the
    mould line side.

    The V axis is along the web.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Normal(Vector3DT):
    """
    A unit normal vector to a surface.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NormalBallastDraught(QuantityT):
    """
    The Vessel draught at normal ballast, Tnb.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Offset(QuantityT):
    """
    An offset from a reference plane or surface.

    A positive offset value is in the direction of the surface normal
    vector. Give an Offset=0 if there is no offset from the referred
    object.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OffsetDirection(Vector3DT):
    """
    The direction of an offset from a reference object.

    The direction is only interpreted if a non-zero Offset is given.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OffsetU(QuantityT):
    """
    The offset from stiffener trace line of cross-section in local U
    direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OffsetV(QuantityT):
    """
    The offset from stiffener trace-line of cross-section in local V
    direction.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Origin(Point3DT):
    """
    The origin of a local or global coordinate system.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Overshoot(QuantityT):
    """
    The overshoot of the flange beyond the web (LBarOF) or of the web above
    the flange (LBarOW).

    It is included in the gross Width or Height, respectively.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Permeability(QuantityT):
    """
    The permeability specifies the amount by which the Cargo takes up
    water.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PhysicalCenterOfGravity(Point3DT):
    """
    The physical volumetric mass centre of gravity of the structure part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PhysicalDryWeight(QuantityT):
    """
    The physical volumetric dry weight of the structure part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Point3D(Point3DT):
    """
    Compact definition of a point in 3D space composed of a sequence of
    three double values representing X, Y and Z coordinate values all of
    the same unit given by the unit ID.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PointOnSurface(Point3DT):
    """
    For multiple surface solutions, a point on the target surface must be
    provided.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PoissonRatio(QuantityT):
    """
    The material Poisson's ratio.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Position(Point3DT):
    """
    The position of the inclination of the cross-section.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PrimaryAxis(Vector3DT):
    """
    The unit vector of the local X-axis (U-Axis) given in global Coordinate
    System.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Quantity(QuantityT):
    """
    Abstract base class for all types with values carrying a unit: Q = v *
    u.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Radius(QuantityT):
    """
    The radius of the parent element.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ReferenceBase(ReferenceBaseT):
    """
    Abstract type which all reference pointers must inherit from.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ReferenceLocation(QuantityT):
    """
    Location on the reference axis.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ReferencePlane(ReferencePlaneT):
    """
    The concept of a reference plane which is typically used to define an
    unbounded geometry.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ReliefValvePressure(QuantityT):
    """
    Pressure valve opening pressure when exceeding the general value.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RenewalThickness(QuantityT):
    """
    Renewal thickness refers to the minimum allowable plate or structural
    member thickness, below which steel renewal must be carried out.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RuleLength(QuantityT):
    """
    The Rule length $L$ is the distance, in metres, measured on the
    waterline at the scantling draught from the fore side of the stem to
    the after side of the rudder post, or the centre of the rudder stock if
    there is no rudder post. $L$ is not to be less than 96%, and need not
    be greater than 97%, of the extreme length on the waterline at the
    scantling draught.

    In ships without rudder stock (e.g. ships fitted with azimuth
    thrusters), the Rule length $L$ is to be taken equal to 97% of the
    extreme length on the waterline at the scantling draught. In ships with
    unusual stern and bow arrangement the Rule length $L$ will be specially
    considered.(ref. IACS S2 Definition of Ship's Length $L$ and of Block
    Coefficient $C_b$ - S2.1 Rule Length).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ScantlingDraught(QuantityT):
    """
    Design draught moulded, fully loaded condition, Td.

    The summer load draught used by the classification society in its
    calculations for structural integrity and strength (see ISO 10303-218,
    section 4.2.32.6).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SecondaryAxis(Vector3DT):
    """
    The unit vector of the local Y-axis (V-Axis) given in global Coordinate
    System.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ShipDesignation(ShipDesignationT):
    """
    The different types of identification given to the ship in order that
    it can be categorised by any shipping related organisation.

    It contains the minimal information which might be available about the
    ship.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SlammingDraughtEmptyFp(QuantityT):
    """
    The design slamming draught at FP (all ballast tanks empty), Tf-e.
    """

    class Meta:
        name = "SlammingDraughtEmptyFP"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SlammingDraughtFullFp(QuantityT):
    """
    The Vessel draught at FP used when calculating design slamming loads
    (all ballast tanks full), Tf-f.
    """

    class Meta:
        name = "SlammingDraughtFullFP"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SpeedFactor(QuantityT):
    """
    Speed factor Cav.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Start(QuantityT):
    """
    The location of Frame 0 in the frame table.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StartPoint(Point3DT):
    """
    The start position of the segment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StatutoryData(StatutoryDataT):
    """
    The vessel statutory information.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StowageFactor(QuantityT):
    """
    The StowageFactor specifies the average specific volume for a dry
    cargo.

    The stowage factor is usually expressed as the volume in cubic meters
    that is occupied by one metric ton of the cargo.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StowageHeight(QuantityT):
    """
    Z coordinate of dry bulk stowage height.

    If not specified, top of cargo room will be used.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SweepLength(QuantityT):
    """
    The sweep length used to extrude a surface from a base curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ThermalExpansionCoefficient(QuantityT):
    """
    The material thermal expansion coefficient.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Thickness(QuantityT):
    """
    The thickness of the parent element.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Tip(Point3DT):
    """
    The origin or centre of the cone at the top.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class TipRadius(QuantityT):
    """
    Cone tip radius, use radius =0 if not given.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Tonnage(QuantityT):
    """
    The numerical value resulting from the tonnage calculation (see ISO
    10303-215, section 4.2.165.3).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class TorsionConstant(QuantityT):
    """
    The torsional constant is calculated from the cross-section and
    determines the torsional rigidity together with the shear modulus.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Udirection(Vector3DT):
    """
    Local U direction in a local coordinate system.
    """

    class Meta:
        name = "UDirection"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UknotVector(KnotVectorT):
    """
    The knot-vector in U direction is a list of m=n+p+1 knots where p is
    the polynomial basis degree and n is the number of control points.

    The knot vector consists of a non-decreasing sequence of values. Knot
    multiplicities can be included. A knot multiplicity means that a knot
    value can be repeated up to p+1 times.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UltimateStress(QuantityT):
    """
    The material ultimate stress.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnboundedGridRefT(ReferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "UnboundedGridRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_REFERENCE_PLANE,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class UnboundedSurfaceRefT(ReferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: The OCX entity type which is referenced.
    """

    class Meta:
        name = "UnboundedSurfaceRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: UnboundedSurfaceRefTRefType = field(
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class UnitCargoT:
    """
    Type definition of dry cargo properties, reference is made to ISO
    10303-215:2004.
    """

    class Meta:
        name = "UnitCargo_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    unit_cargo_type: None | UnitCargoTypeValue = field(
        default=None,
        metadata={
            "name": "unitCargoType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Unose(QuantityT):
    """
    The bracket nose depth at the local U end of the bracket.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnweldedTensileStrength(QuantityT):
    """
    The maximum stress the material can withstand before breaking.

    Properties of the base material before welding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnweldedYieldStrength(QuantityT):
    """
    Yield strength of the base material before welding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UpperDeckArea(QuantityT):
    """
    Projected area of upper deck forward 0.2 L.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UpperRadius(QuantityT):
    """
    The upper radius of an opening or a slot.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UserDefinedParameterT(QuantityT):
    class Meta:
        name = "UserDefinedParameter_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    description: Description = field(
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Vdirection(Vector3DT):
    """
    Local V direction in a local coordinate system.
    """

    class Meta:
        name = "VDirection"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Vector3D(Vector3DT):
    """
    Unit vector of length 1.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VknotVector(KnotVectorT):
    """
    The knot-vector in V direction is a list of m=n+p+1 knots where p is
    the polynomial basis degree and n is the number of control points.

    The knot vector consists of a non-decreasing sequence of values. Knot
    multiplicities can be included. A knot multiplicity means that a knot
    value can be repeated up to p+1 times.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Vnose(QuantityT):
    """
    The bracket nose depth at the local V end of the bracket.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Volume(QuantityT):
    """
    The volume of a compartment or space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VoluntaryFlangeThicknessAddition(QuantityT):
    """
    Voluntary stiffener flange thickness addition.

    Voluntary thickness addition is the thickness that is voluntarily added
    by the owner or builder as extra margin against corrosion wastage,
    beyond what is required by the applicable rules.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VoluntaryWebThicknessAddition(QuantityT):
    """
    Voluntary stiffener web thickness addition.

    Voluntary thickness addition is the thickness that is voluntarily added
    by the owner or builder as extra margin against corrosion wastage,
    beyond what is required by the applicable rules.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WaterPlaneArea(QuantityT):
    """
    The area of water-plane forward 0.2 L at scantling draught Td.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebCutBackAngle(QuantityT):
    """
    Snipe angle of stiffener web, measured between the web cut-back line
    and the stiffener longitudinal direction (the trace-line), as on 2D
    drawings.

    A square cut corresponds to 90 degrees.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebDirection(Vector3DT):
    """
    Direction of the stiffener web.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebNoseHeight(QuantityT):
    """
    Nose height of sniped stiffener web.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebRenewalThickness(QuantityT):
    """
    The web renewal thickness of the profile.

    Renewal thickness refers to the minimum allowable web thickness, below
    which steel renewal must be carried out.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebThickness(QuantityT):
    """
    The thickness of the web.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WeldedTensileStrength(QuantityT):
    """
    The maximum stress the material can withstand before breaking.

    Properties after welding, where strength typically decreases due to
    thermal effects.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WeldedYieldStrength(QuantityT):
    """
    Yield strength.

    Properties after welding, where strength typically decreases due to
    thermal effects.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Width(QuantityT):
    """
    The width of the parent element.

    For bar sections, the gross dimension of the box enclosing the profile.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class X(QuantityT):
    """
    The X component of a vector or a position.

    The value is a Quantity carrying a unit definition.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Y(QuantityT):
    """
    The Y component of a vector or a position.

    The value is a Quantity carrying a unit definition.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class YieldStress(QuantityT):
    """
    The material yield stress.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class YoungsModulus(QuantityT):
    """
    The material elasticity modulus.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Z(QuantityT):
    """
    The Z component of a vector or a position.

    The value is a Quantity carrying a unit definition.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ZposDeckline(QuantityT):
    """
    Vertical distance from baseline to deck-line at FE.
    """

    class Meta:
        name = "ZPosDeckline"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ZposOfDeck(QuantityT):
    """
    Z coordinate of the bulkhead deck.
    """

    class Meta:
        name = "ZPosOfDeck"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class AmountOfSubstance(AmountOfSubstanceType):
    """
    Element containing the dimension of the quantity amount of substance.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class ElectricCurrent(ElectricCurrentType):
    """
    Element containing the dimension of the quantity electric current.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class EnumeratedRootUnitType:
    """
    Type for the element for a root unit (from an extensive enumerated
    list) allowing an optional prefix and power.

    E.g., mm^2.

    Attributes:
        unit: Unit identifier; the enumerated list is basically English
            unit names in lowercase, with a few upper case exceptions,
            e.g., 32F, mmHg, pH.
        source_url: Relevant URL for available information.
        prefix: Prefix identifier; e.g., m, k, M, G.  [Enumeration order
            is by prefix magnitude (Y to y) followed by binary
            prefixes.]
        power_numerator: An integer exponent of the unit.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    unit: EnumeratedRootUnitTypeUnit = field(
        metadata={
            "type": "Attribute",
        }
    )
    source_url: None | str = field(
        default=None,
        metadata={
            "name": "sourceURL",
            "type": "Attribute",
        },
    )
    prefix: None | EnumeratedRootUnitTypePrefix = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    power_numerator: int = field(
        default=1,
        metadata={
            "name": "powerNumerator",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class Length(LengthType):
    """
    Element containing the dimension of the quantity length.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class LuminousIntensity(LuminousIntensityType):
    """
    Element containing the dimension of the quantity luminous intensity.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class Mass(MassType):
    """
    Element containing the dimension of the quantity mass.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class NameType:
    """
    Type for name.

    Used for names in units, quantities, and prefixes.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    value: str = field(default="")
    lang: None | str | LangValue = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )


@dataclass(slots=True, kw_only=True)
class ThermodynamicTemperature(ThermodynamicTemperatureType):
    """
    Element containing the dimension of the quantity thermodynamic
    temerature.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class Time(TimeType):
    """
    Element containing the dimension of the quantity time.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class UnitSymbol(SymbolType):
    """
    Element containing various unit symbols.

    Examples include Aring (ASCII), Å (HTML).
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class ApplicationRef(ApplicationRefT):
    """
    The ApplicationRef element is meant to relate the parent element
    (Product, Representation, etc.) back to the owning entity in the
    sending application.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulbFlatT:
    """
    BulbFlat type.

    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        web_thickness:
        width: The overall width of the bulb including the web
            thickness, i.e. the gross width of the box enclosing the
            profile.
        flange_width: DEPRECATED since 3.3.0, use Width (same meaning).
            Will be removed in 4.0.0.
        bulb_angle:
        bulb_outer_radius:
        bulb_inner_radius:
        bulb_top_radius:
        bulb_bottom_radius:
    """

    class Meta:
        name = "BulbFlat_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: None | Width = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    flange_width: None | FlangeWidth = field(
        default=None,
        metadata={
            "name": "FlangeWidth",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulb_angle: BulbAngle = field(
        metadata={
            "name": "BulbAngle",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    bulb_outer_radius: BulbOuterRadius = field(
        metadata={
            "name": "BulbOuterRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    bulb_inner_radius: None | BulbInnerRadius = field(
        default=None,
        metadata={
            "name": "BulbInnerRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulb_top_radius: None | BulbTopRadius = field(
        default=None,
        metadata={
            "name": "BulbTopRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulb_bottom_radius: None | BulbBottomRadius = field(
        default=None,
        metadata={
            "name": "BulbBottomRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class BulkCargoT:
    """
    Type definition of dry cargo properties, reference is made to ISO
    10303-215:2004.

    Attributes:
        density: The density of ballast, bunker or dry cargo content.
        stowage_factor:
        permeability:
        angle_of_repose:
        bulk_cargo_type:
    """

    class Meta:
        name = "BulkCargo_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    density: Density = field(
        metadata={
            "name": "Density",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    stowage_factor: None | StowageFactor = field(
        default=None,
        metadata={
            "name": "StowageFactor",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    permeability: None | Permeability = field(
        default=None,
        metadata={
            "name": "Permeability",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    angle_of_repose: None | AngleOfRepose = field(
        default=None,
        metadata={
            "name": "AngleOfRepose",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulk_cargo_type: None | BulkCargoTypeValue = field(
        default=None,
        metadata={
            "name": "bulkCargoType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CatalogueBracketRefT(CatalogueRefT):
    """
    Type definition of the reference to a catalogue bracket.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "CatalogueBracketRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_CATALOGUE_BRACKET,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class CatalogueRef(CatalogueRefT):
    """
    A reference to a catalogue item.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CellRef(CellRefT):
    """
    A reference to a Compartment cell.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CompartmentPropertiesT:
    """
    Type definition of the physical properties of a compartment volume
    (COG, air pipe top).

    Attributes:
        center_of_gravity: COG of the closed space.
        volume:
        air_pipe_height:
        filling_height: The filling height specifies the maximum height
            for filling of the tank compartment.
        relief_valve_pressure:
    """

    class Meta:
        name = "CompartmentProperties_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    center_of_gravity: CenterOfGravity = field(
        metadata={
            "name": "CenterOfGravity",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    volume: Volume = field(
        metadata={
            "name": "Volume",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    air_pipe_height: None | AirPipeHeight = field(
        default=None,
        metadata={
            "name": "AirPipeHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    filling_height: None | FillingHeight = field(
        default=None,
        metadata={
            "name": "FillingHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    relief_valve_pressure: None | ReliefValvePressure = field(
        default=None,
        metadata={
            "name": "ReliefValvePressure",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ConnectionConfigurationRef(ConnectionConfigurationRefT):
    """
    A reference to a stiffener connection configuration.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ContourBoundsT:
    """
    The type definition of the ContourBounds.

    Attributes:
        contour_start:
        contour_end:
        contour_mid_point: If the contour bound is a closed curve, a mid
            point must be provided to identify the correct segment.
    """

    class Meta:
        name = "ContourBounds_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    contour_start: ContourStart = field(
        metadata={
            "name": "ContourStart",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    contour_end: ContourEnd = field(
        metadata={
            "name": "ContourEnd",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    contour_mid_point: None | ContourMidPoint = field(
        default=None,
        metadata={
            "name": "ContourMidPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ControlPoint(ControlPointT):
    """
    A NURBS control point composed of a weight and spatial position.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CustomProperty(CustomPropertyT):
    """
    A generic custom property type with a key, value pair and optional
    unit.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DocumentBaseT:
    """
    Type definition of the abstract base class for the XML document defined
    in this schema.

    Attributes:
        header:
        schema_version: Current XML schema version (format x.y.z). x:
            Incremented for backward incompatible changes (e.g. adding a
            required attribute). y: Major backward compatible changes
            (e.g. adding a new node, fixing major CRs). z: Minor
            backward compatible changes (e.g. adding an optional
            attribute).
        language: Language used by the application.
    """

    class Meta:
        name = "DocumentBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    header: Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    schema_version: str = field(
        init=False,
        default="3.3.0rc1",
        metadata={
            "name": "schemaVersion",
            "type": "Attribute",
            "required": True,
        },
    )
    language: str = field(
        default="en",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class EndCutRef(EndCutRefT):
    """
    A reference to the Stiffener end cut detail.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ExternalGeometryRef(ExternalGeometryRefT):
    """
    The ExternalGeometryRef element is used to point to an external
    geometry representation of the parent entity (e.g.

    Plate, Stiffener, Bracket, Member).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FeatureCopeT:
    """
    Cope parameters.

    On a stiffener end cut, the dimensions are measured as described below;
    on a bracket, see BracketCope_T.

    Attributes:
        cope_radius:
        cope_length: The length of the cope measured along the stiffener
            trace-line (X-axis) from the end of the stiffener to the
            centre of the cope radius.
        cope_height: The height of the cope measured along the cross
            section local V-direction from the root point to the centre
            of the cope radius.
    """

    class Meta:
        name = "FeatureCope_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    cope_radius: CopeRadius = field(
        metadata={
            "name": "CopeRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    cope_length: None | CopeLength = field(
        default=None,
        metadata={
            "name": "CopeLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cope_height: None | CopeHeight = field(
        default=None,
        metadata={
            "name": "CopeHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class FlangeEdgeReinforcementT:
    """
    Attributes:
        flange_width: The width of the bracket flange edge
            reinforcement.
        radius: The bend radius of the transition zone between bracket
            web and bracket flange.
        flange_snipe_angle: Snipe angle of the flange end, measured in
            the flange plane from the square end (a line perpendicular
            to the flange free edge). Absence or a value of 0 means a
            square flange end. Introduced in 3.3.0.
        flange_direction: Flange direction relative to the bracket
            surface normal. Introduced in 3.3.0.
    """

    class Meta:
        name = "FlangeEdgeReinforcement_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    flange_width: FlangeWidth = field(
        metadata={
            "name": "FlangeWidth",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    radius: Radius = field(
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_snipe_angle: None | QuantityT = field(
        default=None,
        metadata={
            "name": "FlangeSnipeAngle",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    flange_direction: None | FlangeEdgeReinforcementTFlangeDirection = field(
        default=None,
        metadata={
            "name": "flangeDirection",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class FlatBarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U). For a flat bar
            this equals the bar thickness.
    """

    class Meta:
        name = "FlatBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class GaseousCargoT:
    """
    Type definition of Liquid cargo physical properties.

    Attributes:
        density: The density of the gaseous cargo.
        carriage_pressure:
        liquid_state: Set to True if the gaseous cargo is carried in a
            liquid state.
        liquid_cargo_type: The liquid cargo types after ISO
            10303-215:2004.
    """

    class Meta:
        name = "GaseousCargo_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    density: Density = field(
        metadata={
            "name": "Density",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    carriage_pressure: None | CarriagePressure = field(
        default=None,
        metadata={
            "name": "CarriagePressure",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    liquid_state: bool = field(
        default=False,
        metadata={
            "name": "liquidState",
            "type": "Attribute",
        },
    )
    liquid_cargo_type: None | LiquidCargoTypeValue = field(
        default=None,
        metadata={
            "name": "liquidCargoType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class HalfRoundBarT:
    """
    Attributes:
        diameter: The HalfRoundBar diameter. The HalfRoundBar height is
            D/2.
    """

    class Meta:
        name = "HalfRoundBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    diameter: Diameter = field(
        metadata={
            "name": "Diameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class HexagonBarT:
    """
    Attributes:
        height: Gross profile height: the distance between two opposite
            parallel sides (across flats).
    """

    class Meta:
        name = "HexagonBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class HoleRefT(CatalogueRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "HoleRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_HOLE2_D,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class IbarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
    """

    class Meta:
        name = "IBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class InclinationT:
    """
    Type definition of inclination of stiffener or member along its trace
    line (web and flange directions).

    Attributes:
        web_direction:
        flange_direction: Direction of the stiffener flange. Always
            required to determine the material side of symmetric
            profiles.
        position:
    """

    class Meta:
        name = "Inclination_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    web_direction: WebDirection = field(
        metadata={
            "name": "WebDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_direction: FlangeDirection = field(
        metadata={
            "name": "FlangeDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    position: Position = field(
        metadata={
            "name": "Position",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class LbarOfT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
        overshoot:
    """

    class Meta:
        name = "LBarOF_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    overshoot: Overshoot = field(
        metadata={
            "name": "Overshoot",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class LbarOwT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
        overshoot: Overshoot of the web above the flange. It is included
            in the gross Height.
    """

    class Meta:
        name = "LBarOW_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    overshoot: Overshoot = field(
        metadata={
            "name": "Overshoot",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class LbarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
    """

    class Meta:
        name = "LBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class LiquidCargoT:
    """
    Type definition of Liquid cargo physical properties.

    Attributes:
        density: The density of ballast, bunker or liquid cargo content.
        carriage_pressure:
        liquid_cargo_type:
    """

    class Meta:
        name = "LiquidCargo_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    density: Density = field(
        metadata={
            "name": "Density",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    carriage_pressure: None | CarriagePressure = field(
        default=None,
        metadata={
            "name": "CarriagePressure",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    liquid_cargo_type: None | LiquidCargoTypeValue = field(
        default=None,
        metadata={
            "name": "liquidCargoType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class MassPropertiesT:
    """
    Type definition of mass properties of structure objects (weight and
    centre of gravity).

    Attributes:
        moulded_dry_weight:
        moulded_center_of_gravity: The idealised moulded centre of
            gravity of the structure part.
        physical_dry_weight: The physical volumetric dry weight of the
            structure part
        physical_center_of_gravity:
    """

    class Meta:
        name = "MassProperties_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    moulded_dry_weight: MouldedDryWeight = field(
        metadata={
            "name": "MouldedDryWeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    moulded_center_of_gravity: MouldedCenterOfGravity = field(
        metadata={
            "name": "MouldedCenterOfGravity",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    physical_dry_weight: None | PhysicalDryWeight = field(
        default=None,
        metadata={
            "name": "PhysicalDryWeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    physical_center_of_gravity: None | PhysicalCenterOfGravity = field(
        default=None,
        metadata={
            "name": "PhysicalCenterOfGravity",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class MaterialRefT(CatalogueRefT):
    """
    Type definition.
    """

    class Meta:
        name = "MaterialRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: MaterialRefTypeT = field(
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Nurbsproperties(NurbspropertiesT):
    """
    Properties of the basis functions in surface V direction.
    """

    class Meta:
        name = "NURBSproperties"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OctagonBarT:
    """
    Attributes:
        height: Gross profile height and width: the distance between two
            opposite parallel sides (across flats).
    """

    class Meta:
        name = "OctagonBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class PlateMaterialRefT(CatalogueRefT):
    """
    Type definition.
    """

    class Meta:
        name = "PlateMaterialRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    thickness: Thickness = field(
        metadata={
            "name": "Thickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    renewal_thickness: None | RenewalThickness = field(
        default=None,
        metadata={
            "name": "RenewalThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    voluntary_thickness_addition: None | VoluntaryThicknessAddition = field(
        default=None,
        metadata={
            "name": "VoluntaryThicknessAddition",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ref_type: MaterialRefTypeT = field(
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class PositionsT:
    class Meta:
        name = "Positions_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    point3_d: list[Point3D] = field(
        default_factory=list,
        metadata={
            "name": "Point3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 3,
            "max_occurs": 3,
        },
    )


@dataclass(slots=True, kw_only=True)
class PrincipalParticularsT:
    """
    Type definition of the main vessel particulars required by the Society.

    Attributes:
        lpp:
        rule_length:
        block_coefficient:
        fp_pos:
        moulded_breadth:
        moulded_depth:
        scantling_draught:
        design_speed:
        freeboard_length:
        normal_ballast_draught: The minimum design normal ballast
            draught amidships, Tnb, in m, at which the strength
            requirements for the ship's structure are met.
        minimum_ballast_draught: The minimum ballast draught amidships,
            in m: the lowest draught in any ballast condition in the
            loading manual, including both departure and arrival
            conditions.
        heavy_ballast_draught: This is the minimum design heavy ballast
            draught amidships, considered for ships with heavy ballast
            condition.
        slamming_draught_empty_fp:
        slamming_draught_full_fp:
        length_of_waterline:
        freeboard_deck_height:
        ap_pos:
        zpos_of_deck:
        deepest_equilibrium_wl:
        upper_deck_area:
        water_plane_area:
        zpos_deckline:
        speed_factor:
        has_deadweight_less_than: The ship has a deadweight less than
            50000 tonnes (boolean).
        has_bilge_keel: Whether the vessel has a bilge keel or not.
        freeboard_type: Enumerated free-board types according to ICLL
            1966, Regulation 27. A Type A ship is one which: is designed
            to carry only liquid cargoes in bulk; has a high integrity
            of the exposed deck with only small access openings to cargo
            compartments, closed by watertight gasketed covers of steel
            or equivalent material; and has low permeability of loaded
            cargo compartments. All ships which are not Type A ships
            shall be considered as Type B ships.
        number_of_decks_above: Number of decks above 0.7 D from
            baseline.
    """

    class Meta:
        name = "PrincipalParticulars_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    lpp: Lpp = field(
        metadata={
            "name": "Lpp",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    rule_length: RuleLength = field(
        metadata={
            "name": "RuleLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    block_coefficient: BlockCoefficient = field(
        metadata={
            "name": "BlockCoefficient",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    fp_pos: FpPos = field(
        metadata={
            "name": "FP_Pos",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    moulded_breadth: MouldedBreadth = field(
        metadata={
            "name": "MouldedBreadth",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    moulded_depth: MouldedDepth = field(
        metadata={
            "name": "MouldedDepth",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    scantling_draught: ScantlingDraught = field(
        metadata={
            "name": "ScantlingDraught",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    design_speed: DesignSpeed = field(
        metadata={
            "name": "DesignSpeed",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    freeboard_length: FreeboardLength = field(
        metadata={
            "name": "FreeboardLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    normal_ballast_draught: None | NormalBallastDraught = field(
        default=None,
        metadata={
            "name": "NormalBallastDraught",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    minimum_ballast_draught: None | MinimumBallastDraught = field(
        default=None,
        metadata={
            "name": "MinimumBallastDraught",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    heavy_ballast_draught: None | HeavyBallastDraught = field(
        default=None,
        metadata={
            "name": "HeavyBallastDraught",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    slamming_draught_empty_fp: None | SlammingDraughtEmptyFp = field(
        default=None,
        metadata={
            "name": "SlammingDraughtEmptyFP",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    slamming_draught_full_fp: None | SlammingDraughtFullFp = field(
        default=None,
        metadata={
            "name": "SlammingDraughtFullFP",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    length_of_waterline: None | LengthOfWaterline = field(
        default=None,
        metadata={
            "name": "LengthOfWaterline",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    freeboard_deck_height: None | FreeboardDeckHeight = field(
        default=None,
        metadata={
            "name": "FreeboardDeckHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ap_pos: None | ApPos = field(
        default=None,
        metadata={
            "name": "AP_Pos",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    zpos_of_deck: None | ZposOfDeck = field(
        default=None,
        metadata={
            "name": "ZPosOfDeck",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    deepest_equilibrium_wl: None | DeepestEquilibriumWl = field(
        default=None,
        metadata={
            "name": "DeepestEquilibriumWL",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    upper_deck_area: None | UpperDeckArea = field(
        default=None,
        metadata={
            "name": "UpperDeckArea",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    water_plane_area: None | WaterPlaneArea = field(
        default=None,
        metadata={
            "name": "WaterPlaneArea",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    zpos_deckline: None | ZposDeckline = field(
        default=None,
        metadata={
            "name": "ZPosDeckline",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    speed_factor: None | SpeedFactor = field(
        default=None,
        metadata={
            "name": "SpeedFactor",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    has_deadweight_less_than: None | bool = field(
        default=None,
        metadata={
            "name": "hasDeadweightLessThan",
            "type": "Attribute",
        },
    )
    has_bilge_keel: None | bool = field(
        default=None,
        metadata={
            "name": "hasBilgeKeel",
            "type": "Attribute",
        },
    )
    freeboard_type: FreeboardTypeValue = field(
        default=FreeboardTypeValue.A,
        metadata={
            "name": "freeboardType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    number_of_decks_above: None | int = field(
        default=None,
        metadata={
            "name": "numberOfDecksAbove",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class RectangularTubeT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        thickness:
    """

    class Meta:
        name = "RectangularTube_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    thickness: Thickness = field(
        metadata={
            "name": "Thickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class RoundBarT:
    """
    Attributes:
        diameter: Profile diameter.
    """

    class Meta:
        name = "RoundBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    diameter: Diameter = field(
        metadata={
            "name": "Diameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class SectionPropertiesT:
    """
    Generic bar section properties.

    Attributes:
        area: Cross-section area.
        neutral_axis_u:
        neutral_axis_v:
        inertia_u:
        inertia_v:
        torsion_constant:
    """

    class Meta:
        name = "SectionProperties_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    area: Area = field(
        metadata={
            "name": "Area",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    neutral_axis_u: NeutralAxisU = field(
        metadata={
            "name": "NeutralAxisU",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    neutral_axis_v: NeutralAxisV = field(
        metadata={
            "name": "NeutralAxisV",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    inertia_u: InertiaU = field(
        metadata={
            "name": "InertiaU",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    inertia_v: InertiaV = field(
        metadata={
            "name": "InertiaV",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    torsion_constant: None | TorsionConstant = field(
        default=None,
        metadata={
            "name": "TorsionConstant",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SectionRefT(CatalogueRefT):
    """
    Type definition.

    Attributes:
        offset_u:
        offset_v:
        flange_renewal_thickness:
        web_renewal_thickness:
        voluntary_flange_thickness_addition:
        voluntary_web_thickness_addition:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "SectionRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    offset_u: OffsetU = field(
        metadata={
            "name": "OffsetU",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    offset_v: OffsetV = field(
        metadata={
            "name": "OffsetV",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_renewal_thickness: None | FlangeRenewalThickness = field(
        default=None,
        metadata={
            "name": "FlangeRenewalThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    web_renewal_thickness: None | WebRenewalThickness = field(
        default=None,
        metadata={
            "name": "WebRenewalThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    voluntary_flange_thickness_addition: (
        None | VoluntaryFlangeThicknessAddition
    ) = field(
        default=None,
        metadata={
            "name": "VoluntaryFlangeThicknessAddition",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    voluntary_web_thickness_addition: None | VoluntaryWebThicknessAddition = (
        field(
            default=None,
            metadata={
                "name": "VoluntaryWebThicknessAddition",
                "type": "Element",
                "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            },
        )
    )
    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_BAR_SECTION,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class SquareBarT:
    """
    Attributes:
        height: Gross profile height and width: the side length of the
            square bar.
    """

    class Meta:
        name = "SquareBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class StructureRefT(GuidreferenceBaseT):
    """
    Type definition.
    """

    class Meta:
        name = "StructureRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SweepT:
    """
    Type definition of a sweep extent defined by a direction and length.

    Attributes:
        vector3_d: The sweep direction given by a Unit vector of length
            1.
        sweep_length: The extent of the sweep.
    """

    class Meta:
        name = "Sweep_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    vector3_d: Vector3D = field(
        metadata={
            "name": "Vector3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    sweep_length: SweepLength = field(
        metadata={
            "name": "SweepLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class TbarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
    """

    class Meta:
        name = "TBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class TonnageDataT:
    """
    The information pertinent to the tonnage of the ship.
    """

    class Meta:
        name = "TonnageData_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    tonnage: Tonnage = field(
        metadata={
            "name": "Tonnage",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    dead_weight: DeadWeight = field(
        metadata={
            "name": "DeadWeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class TransformationT:
    """
    Type definition for a Local (Orthogonal) Axis System.
    """

    class Meta:
        name = "Transformation_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    origin: Origin = field(
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    primary_axis: PrimaryAxis = field(
        metadata={
            "name": "PrimaryAxis",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    secondary_axis: SecondaryAxis = field(
        metadata={
            "name": "SecondaryAxis",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class TubeT:
    """
    Attributes:
        diameter: The tube diameter.
        thickness:
    """

    class Meta:
        name = "Tube_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    diameter: Diameter = field(
        metadata={
            "name": "Diameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    thickness: Thickness = field(
        metadata={
            "name": "Thickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class UbarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
    """

    class Meta:
        name = "UBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class UNurbsproperties(NurbspropertiesT):
    """
    Properties of the basis functions in surface U direction.
    """

    class Meta:
        name = "U_NURBSproperties"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnboundedGridRef(UnboundedGridRefT):
    """
    An element that makes a reference to a grid definition.

    An offset along the grid reference normal vector can be given.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnboundedSurfaceRef(UnboundedSurfaceRefT):
    """
    The reference to a Surface or SurfaceCollection geometry which is used
    in a LimitedBy.

    The refType shall be ocx:Surface or ocx:SurfaceCollection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnitCargo(UnitCargoT):
    """
    The UnitCargo type is intended for spaces carrying a type of dry cargo
    that is packed or comprises discrete units that can be loaded and
    stored individually on the ship.

    Ref. is made to ISO 10303-215:2004.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UserDefinedParameter(UserDefinedParameterT):
    """
    A user-defined parameter which can be provided to define a user-defined
    BarSection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VNurbsproperties(NurbspropertiesT):
    """
    Properties of the basis functions in surface V direction.
    """

    class Meta:
        name = "V_NURBSproperties"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VesselRefT(GuidreferenceBaseT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "VesselRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_VESSEL,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class ZbarT:
    """
    Attributes:
        height: Gross profile height: the height of the box enclosing
            the profile, measured along the web (local V).
        width: Gross profile width: the width of the box enclosing the
            profile, measured along the flange (local U).
        web_thickness:
        flange_thickness:
    """

    class Meta:
        name = "ZBar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_thickness: WebThickness = field(
        metadata={
            "name": "WebThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    flange_thickness: FlangeThickness = field(
        metadata={
            "name": "FlangeThickness",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class DimensionType:
    """
    Type for dimension.

    Attributes:
        length:
        mass:
        time:
        electric_current:
        thermodynamic_temperature:
        amount_of_substance:
        luminous_intensity:
        id:
        dimensionless: Boolean to designate that a quantity or unit is
            dimensionless.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    length: list[Length] = field(
        default_factory=list,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    mass: list[Mass] = field(
        default_factory=list,
        metadata={
            "name": "Mass",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    time: list[Time] = field(
        default_factory=list,
        metadata={
            "name": "Time",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    electric_current: list[ElectricCurrent] = field(
        default_factory=list,
        metadata={
            "name": "ElectricCurrent",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    thermodynamic_temperature: list[ThermodynamicTemperature] = field(
        default_factory=list,
        metadata={
            "name": "ThermodynamicTemperature",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    amount_of_substance: list[AmountOfSubstance] = field(
        default_factory=list,
        metadata={
            "name": "AmountOfSubstance",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    luminous_intensity: list[LuminousIntensity] = field(
        default_factory=list,
        metadata={
            "name": "LuminousIntensity",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "sequence": 1,
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        }
    )
    dimensionless: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class EnumeratedRootUnit(EnumeratedRootUnitType):
    """
    Element for a root unit (from an extensive enumerated list) allowing an
    optional prefix and power.

    E.g., mm^2.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class UnitName(NameType):
    """
    Element containing the unit name.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class BracketCopeT(FeatureCopeT):
    """
    Type definition of a cope at a bracket corner.

    A bracket cope can only sit at a corner. The cope's local u-v space has
    its origin at corner Ck. The local u direction runs along side Sk, away
    from Ck; the local v direction runs along side Sk-1 (Sn for C1), away
    from Ck. Corners and sides are numbered as defined for BracketSupports.
    CopeLength is measured along u and CopeHeight along v, from Ck to the
    centre of the cope radius. Introduced in 3.3.0.

    Attributes:
        corner: The number k of the bracket corner Ck at which the cope
            sits.
    """

    class Meta:
        name = "BracketCope_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    corner: int = field(
        metadata={
            "type": "Attribute",
            "max_inclusive": 5,
        }
    )


@dataclass(slots=True, kw_only=True)
class BracketRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "BracketRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_BRACKET,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class BulbFlat(BulbFlatT):
    """
    Bulb bar, rolled or welded.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BulkCargo(BulkCargoT):
    """
    A bulk cargo is a type of dry cargo that is solid cargo that is not
    packed, but is carried loose.

    Ref. is made to ISO 10303-215:2004.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CatalogueBracketRef(CatalogueBracketRefT):
    """
    A reference to a catalogue bracket.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CellConnectionT:
    """
    Type definition for connecting cells to a compartment.

    Attributes:
        cell_ref: A reference to the two connected compartment cells.
    """

    class Meta:
        name = "CellConnection_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    cell_ref: list[CellRef] = field(
        default_factory=list,
        metadata={
            "name": "CellRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )


@dataclass(slots=True, kw_only=True)
class CompartmentProperties(CompartmentPropertiesT):
    """
    The physical properties of a compartment volume (COG, air pipe top).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ContourBounds(ContourBoundsT):
    """
    The definition of a contour bound.

    The contour bound defines the contour curve start and end points.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ControlPtListT:
    """
    Type definition.

    Attributes:
        control_point: The number of control points must be minimum 2.
            The control point is composed of point in 3D space and an
            optional weight.
    """

    class Meta:
        name = "ControlPtList_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    control_point: list[ControlPoint] = field(
        default_factory=list,
        metadata={
            "name": "ControlPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 2,
        },
    )


@dataclass(slots=True, kw_only=True)
class CustomPropertiesT:
    class Meta:
        name = "CustomProperties_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    custom_property: list[CustomProperty] = field(
        default_factory=list,
        metadata={
            "name": "CustomProperty",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class DocumentBase(DocumentBaseT):
    """
    Abstract base class for the XML document defined in this schema.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FeatureCope(FeatureCopeT):
    """
    Parameters of cope features defining additional bracket or stiffener
    end cut details.

    From 3.3.0, bracket copes should use BracketCope; FeatureCope on a
    bracket is deprecated.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlangeEdgeReinforcement(FlangeEdgeReinforcementT):
    """
    Bracket flange edge reinforcement parameters.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FlatBar(FlatBarT):
    """
    Flat bar, rolled or cut from plate.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class GaseousCargo(GaseousCargoT):
    """
    Gaseous cargo properties, reference is made to ISO 10303-215:2004.

    A gaseous cargo is a type of Cargo that has a natural condition of a
    non-solid, non-liquid gaseous state.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HalfRoundBar(HalfRoundBarT):
    """
    Half round bar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HexagonBar(HexagonBarT):
    """
    A symmetrical hexagon shaped bar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HoleContourRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "HoleContourRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_HOLE2_DCONTOUR,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class HoleRef(HoleRefT):
    """
    A reference to a catalogue 2D hole.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Ibar(IbarT):
    """
    I-section bar, rolled or welded.
    """

    class Meta:
        name = "IBar"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Inclination(InclinationT):
    """
    The inclination of the cross-section of a stiffener or a pillar along
    its trace line.

    A vector pair giving the local orientation of the web and flange
    directions at the point given by the Position element. The
    FlangeDirection is mandatory, also for symmetrical cross-sections,
    where it determines the web material side. Only one inclination is
    necessary for a non-twisted (straight) stiffener or pillar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Lbar(LbarT):
    """
    An angle bar, rolled or welded.
    """

    class Meta:
        name = "LBar"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LbarOf(LbarOfT):
    """
    Welded angle bar where the flange has an overshoot beyond the web.
    """

    class Meta:
        name = "LBarOF"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LbarOw(LbarOwT):
    """
    Welded angle bar where the web has an overshoot above the flange.
    """

    class Meta:
        name = "LBarOW"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LiquidCargo(LiquidCargoT):
    """
    Liquid cargo properties, reference is made to ISO 10303-215:2004.

    A liquid cargo is a type of Cargo whose natural condition is a
    non-solid, non-gaseous liquid state.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LocalCartesian(TransformationT):
    """
    To specify a Local (Orthogonal) Axis System Origin and two of the local
    X,Y,Z axes need to be specified.

    When used to specify a Plane the XY (UV) plane is considered. Optional
    if the coordinate system is referring to the global coordinate frame
    (world coordinates).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LugPlateRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        connection_length: Length of lug plate connection welded to
            stiffener web.
        distance_above:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "LugPlateRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connection_length: ConnectionLength = field(
        metadata={
            "name": "ConnectionLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    distance_above: DistanceAbove = field(
        metadata={
            "name": "DistanceAbove",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_PLATE,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class MassProperties(MassPropertiesT):
    """
    The mass properties of structure objects (weight and centre of
    gravity).

    These properties are provided by the exporting application and can be
    used as a quality measure by the receiving application to ensure
    correctness of the import. Both moulded and volume properties can be
    provided. The volume properties represent the physical mass property of
    the structure part, while the moulded properties are idealised.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MaterialRef(MaterialRefT):
    """
    A reference to a material in the catalogue.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OctagonBar(OctagonBarT):
    """
    An octagon shaped bar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PillarRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "PillarRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_PILLAR,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class PlateMaterial(PlateMaterialRefT):
    """
    Definition of the Plate material and plate thickness.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PlateRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "PlateRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_PLATE,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class Positions(PositionsT):
    """
    3 3D-Points defining the circumcircle.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PrincipalParticulars(PrincipalParticularsT):
    """
    Main vessel particulars required by the Society.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RectangularTube(RectangularTubeT):
    """
    Rectangular tube.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RoundBar(RoundBarT):
    """
    Round bar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SectionProperties(SectionPropertiesT):
    """
    Generic bar section properties.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SectionRef(SectionRefT):
    """
    A reference to the parent's cross-section.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SquareBar(SquareBarT):
    """
    Square bar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StrEdgeReinforcementRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "StrEdgeReinforcementRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_EDGE_REINFORCEMENT,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class StrSeamRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "StrSeamRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_SEAM,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class StrStiffenerRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "StrStiffenerRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_STIFFENER,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class StructureRef(StructureRefT):
    """
    Collection of references to physical structure part instances.

    Typically used as Occurrence in a DesignView.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Sweep(SweepT):
    """
    Definition of the sweep extent by a direction and sweep length.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Tbar(TbarT):
    """
    T-section bar, rolled or welded.
    """

    class Meta:
        name = "TBar"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class TonnageData(TonnageDataT):
    """
    The Vessel tonnage information.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Transformation(TransformationT):
    """
    A concept specifying a local (orthogonal) axis system.

    The Origin and two of the local X,Y,Z axes have to be specified. When
    used to specify a Plane the XY (UV) plane is considered. The third axis
    is found by the cross product of the primary and secondary axis.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Tube(TubeT):
    """
    Circular tube.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Ubar(UbarT):
    """
    U-section bar, rolled or welded.
    """

    class Meta:
        name = "UBar"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VesselRef(VesselRefT):
    """
    A reference to the Vessel.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebStiffenerRefT(StructureRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "WebStiffenerRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_STIFFENER,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class Zbar(ZbarT):
    """
    Z-section bar, rolled or welded.
    """

    class Meta:
        name = "ZBar"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Dimension(DimensionType):
    """
    Element to express the dimension of a unit or quantity in terms of the
    SI base quantities length, mass, time, electric current, thermodynamic
    temperature, amount of substance, and luminous intensity.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class RootUnitsType:
    """
    Type for the container for defining derived units in terms of their
    root units.

    This allows a precise definition of a wide range of units. The goal is
    to improve interoperability among applications and databases which use
    derived units based on commonly encountered base units.

    Attributes:
        enumerated_root_unit: Element for a root unit (from an extensive
            enumerated list) allowing an optional prefix and power.
            E.g., mm^2
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    enumerated_root_unit: list[EnumeratedRootUnit] = field(
        default_factory=list,
        metadata={
            "name": "EnumeratedRootUnit",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        },
    )


@dataclass(slots=True, kw_only=True)
class BoundedRefT(ReferenceBaseT):
    """
    Type description.
    """

    class Meta:
        name = "BoundedRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    contour_bounds: ContourBounds = field(
        metadata={
            "name": "ContourBounds",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    offset: Offset = field(
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    offset_direction: OffsetDirection = field(
        metadata={
            "name": "OffsetDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class BracketCope(BracketCopeT):
    """
    A cope at a bracket corner.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BracketRef(BracketRefT):
    """
    A reference to a structure Bracket instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CellConnection(CellConnectionT):
    """
    Cross flow connection between two cells.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ClassDataT:
    """
    Type definition of the main vessel data including Class Notation
    required by the Classification Society.

    Attributes:
        principal_particulars: Information that specifies design and
            intended performance characteristics of the ship in
            accordance with classification society rules and statutory
            regulations (see ISO 10303-218, section 4.2.36).
        class_notation:
        newbuilding_society:
        identification: The classification society specific identifier
            to a ship, typically the design ID.
        newbuilding_society_name: The common name of the class society
            relevant for operating the ship. Needs only to be specified
            when @newbuildingSociety = OTHER.
        society:
        society_name: The common name of the class society relevant for
            operating the ship. Needs only to be specified when @society
            = OTHER.
    """

    class Meta:
        name = "ClassData_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    principal_particulars: PrincipalParticulars = field(
        metadata={
            "name": "PrincipalParticulars",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    class_notation: None | ClassNotation = field(
        default=None,
        metadata={
            "name": "ClassNotation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    newbuilding_society: ClassificationSociety = field(
        metadata={
            "name": "newbuildingSociety",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    identification: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    newbuilding_society_name: None | str = field(
        default=None,
        metadata={
            "name": "newbuildingSocietyName",
            "type": "Attribute",
        },
    )
    society: None | ClassificationSociety = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    society_name: None | str = field(
        default=None,
        metadata={
            "name": "societyName",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class ConnectedBracketRef(BracketRefT):
    """
    The reference to a connected bracket part of a ConnectionConfiguration.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    position: None | PositionValue = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ControlPtList(ControlPtListT):
    """
    List of control points (X,Y,Z) and their optional weights.

    The number of control points n must be at least degree+1, and never
    less than 2. The number of knots is m = n + degree + 1.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CustomProperties(CustomPropertiesT):
    """
    Container for custom properties.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HoleContourRef(HoleContourRefT):
    """
    A reference to a catalogue 2D hole contour.

    GUIDRef is required, so the referenced Hole2DContour must carry a
    GUIDRef.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LugPlateRef(LugPlateRefT):
    """
    A reference to a structure LugPlate instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PillarRef(PillarRefT):
    """
    A reference to a structure Pillar instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PlateRef(PlateRefT):
    """
    A reference to a structure Plate instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StrEdgeReinforcementRef(StrEdgeReinforcementRefT):
    """
    A reference to a structure EdgeReinforcement instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StrSeamRef(StrSeamRefT):
    """
    A reference to a structure Stiffener instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StrStiffenerRef(StrStiffenerRefT):
    """
    A reference to a structure Stiffener instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebStiffenerRef(WebStiffenerRefT):
    """
    Web stiffener connection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DimensionSetType:
    """
    Type for the dimension container.

    Attributes:
        dimension: Element to express a unit or quantity in terms of the
            SI base quantities length, mass, time, electric current,
            thermodynamic temperature, amount of substance, and luminous
            intensity.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    dimension: list[Dimension] = field(
        default_factory=list,
        metadata={
            "name": "Dimension",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class RootUnits(RootUnitsType):
    """
    Container for defining derived units in terms of their root units.

    This allows a precise definition of a wide range of units. The goal is
    to improve interoperability among applications and databases which use
    derived units based on commonly encountered root units.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class BoundedRef(BoundedRefT):
    """
    A collection of references to objects with geometry that can be used to
    limit an object.

    ContourBounds can be added to aid resolving the closed contour.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CatalogueBracketParametersT:
    """
    Type definition of the common bracket parameters without edge
    reinforcement data.

    Used directly by catalogue brackets, which are planar and unreinforced,
    and extended by BracketParameters_T. Introduced in 3.3.0.

    Attributes:
        arm_length_u:
        arm_length_v:
        udirection: Local U direction of the Bracket
        vdirection: Local V direction of the Bracket.
        origin: The origin or root point of the Bracket. It is also
            corner C1 of the bracket corner and side numbering (see
            BracketSupports).
        unose:
        vnose:
        free_edge_radius:
        feature_cope: DEPRECATED since 3.3.0 for Bracket: superseded by
            BracketCope. A single cope without corner placement,
            retained for backward compatibility with 3.2.0.
        bracket_cope: Copes at the bracket corners, at most one per
            corner. Introduced in 3.3.0.
        number_of_supports: Number of supported (welded) bracket edges.
        bracket_shape: Optional bracket shape classification. If
            omitted, or if the bracket is neither triangular nor
            rectangular, the OuterContour defines the shape. If given,
            the shape shall be consistent with the OuterContour.
            Introduced in 3.3.0.
    """

    class Meta:
        name = "CatalogueBracketParameters_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    arm_length_u: ArmLengthU = field(
        metadata={
            "name": "ArmLengthU",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    arm_length_v: ArmLengthV = field(
        metadata={
            "name": "ArmLengthV",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    udirection: Udirection = field(
        metadata={
            "name": "UDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    vdirection: Vdirection = field(
        metadata={
            "name": "VDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    origin: Origin = field(
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    unose: None | Unose = field(
        default=None,
        metadata={
            "name": "Unose",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    vnose: None | Vnose = field(
        default=None,
        metadata={
            "name": "Vnose",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    free_edge_radius: None | FreeEdgeRadius = field(
        default=None,
        metadata={
            "name": "FreeEdgeRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    feature_cope: None | FeatureCope = field(
        default=None,
        metadata={
            "name": "FeatureCope",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket_cope: list[BracketCope] = field(
        default_factory=list,
        metadata={
            "name": "BracketCope",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 5,
        },
    )
    number_of_supports: None | int = field(
        default=None,
        metadata={
            "name": "numberOfSupports",
            "type": "Attribute",
        },
    )
    bracket_shape: None | CatalogueBracketParametersTBracketShape = field(
        default=None,
        metadata={
            "name": "bracketShape",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CellBoundaryT(BoundedRefT):
    """
    Attributes:
        ref_type: The OCX entity type which bounds the cell.
    """

    class Meta:
        name = "CellBoundary_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: CellBoundaryTRefType = field(
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class ClassificationData(ClassDataT):
    """
    Information that specifies design and intended performance
    characteristics of the ship in accordance with classification society
    rules and statutory regulations (see ISO 10303-218, section 4.2.36).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DoubleBracketT:
    """
    Type definition of DoubleBracket connection.

    Attributes:
        connected_bracket_ref: The reference to a connected bracket part
            of a ConnectionConfiguration. For a double bracket
            connection type, two references must be provided.
    """

    class Meta:
        name = "DoubleBracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connected_bracket_ref: list[ConnectedBracketRef] = field(
        default_factory=list,
        metadata={
            "name": "ConnectedBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )


@dataclass(slots=True, kw_only=True)
class EdgeCurveRefT(BoundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "EdgeCurveRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_FREE_EDGE_CURVE3_D,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class EdgeReinforcementRefT(BoundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "EdgeReinforcementRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_EDGE_REINFORCEMENT,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class GuidboundedRefT(BoundedRefT):
    """
    Abstract base type for bounded references with a mandatory GUIDRef.

    Restricts BoundedRef_T by making GUIDRef required.
    """

    class Meta:
        name = "GUIDBoundedRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    guidref: str = field(
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        }
    )


@dataclass(slots=True, kw_only=True)
class IdBaseT:
    """
    Abstract base type for all types which need to carry an ID.

    Attributes:
        custom_properties:
        id: An identifier for an element unique within the scope of the
            XML file. Each id must be unique within a document. The
            attribute uses the standard XML 1.0 ID type as defined in
            the XML Schema specification. This attribute is required in
            many OCX XML elements and an application should generate
            them automatically.
    """

    class Meta:
        name = "IdBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    custom_properties: None | CustomProperties = field(
        default=None,
        metadata={
            "name": "CustomProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class SingleBracketT:
    """
    Type definition of DoubleBracket connection.
    """

    class Meta:
        name = "SingleBracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connected_bracket_ref: ConnectedBracketRef = field(
        metadata={
            "name": "ConnectedBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class SlotParametersT:
    """
    Type definition of the SlotParameters for a slot cut-out typically used
    in shipbuilding.

    Attributes:
        height: The height of the slot.
        width: The width of the slot.
        upper_radius: Upper radius of slot opening.
        connection_length:
        lower_radius: Lower radius of slot opening.
        lug_plate_ref: Reference to collar or plate lugs welded to the
            stiffener.
        asymmetric:
        slot_type:
    """

    class Meta:
        name = "SlotParameters_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    upper_radius: UpperRadius = field(
        metadata={
            "name": "UpperRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    connection_length: None | ConnectionLength = field(
        default=None,
        metadata={
            "name": "ConnectionLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lower_radius: None | LowerRadius = field(
        default=None,
        metadata={
            "name": "LowerRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lug_plate_ref: list[LugPlateRef] = field(
        default_factory=list,
        metadata={
            "name": "LugPlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    asymmetric: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    slot_type: SlotTypeValue = field(
        default=SlotTypeValue.OPEN,
        metadata={
            "name": "slotType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SurfaceRefT(BoundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "SurfaceRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_SURFACE,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class WebStiffenerWithDoubleBracketT:
    """
    Type definition of Web stiffener with double bracket connection.

    Attributes:
        connected_bracket_ref: Reference to the two connected brackets
            which are part of a ConnectionConfiguration.
        web_stiffener_ref:
    """

    class Meta:
        name = "WebStiffenerWithDoubleBracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connected_bracket_ref: list[ConnectedBracketRef] = field(
        default_factory=list,
        metadata={
            "name": "ConnectedBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    web_stiffener_ref: WebStiffenerRef = field(
        metadata={
            "name": "WebStiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class WebStiffenerWithSingleBracketT:
    """
    Type definition of Web stiffener with single bracket connection.
    """

    class Meta:
        name = "WebStiffenerWithSingleBracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connected_bracket_ref: ConnectedBracketRef = field(
        metadata={
            "name": "ConnectedBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_stiffener_ref: WebStiffenerRef = field(
        metadata={
            "name": "WebStiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class WebStiffenerT:
    """
    Type definition of Web stiffener with single bracket connection.
    """

    class Meta:
        name = "WebStiffener_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    web_stiffener_ref: WebStiffenerRef = field(
        metadata={
            "name": "WebStiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class DimensionSet(DimensionSetType):
    """
    Container for dimensions.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class UnitType:
    """
    Type for the unit.

    Attributes:
        unit_name:
        unit_symbol:
        root_units: Container for defining derived units in terms of
            their root units. This allows a precise definition of a wide
            range of units. The goal is to improve interoperability
            among applications and databases which use derived units
            based on commonly encountered root units.
        id:
        dimension_url: URL to a representation of the unit or quantity
            in terms of the 7 SI base dimensions.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    unit_name: list[UnitName] = field(
        default_factory=list,
        metadata={
            "name": "UnitName",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "min_occurs": 1,
        },
    )
    unit_symbol: list[UnitSymbol] = field(
        default_factory=list,
        metadata={
            "name": "UnitSymbol",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        },
    )
    root_units: None | RootUnits = field(
        default=None,
        metadata={
            "name": "RootUnits",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        }
    )
    dimension_url: None | str = field(
        default=None,
        metadata={
            "name": "dimensionURL",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class BracketParametersT(CatalogueBracketParametersT):
    """
    Type definition of Common parameters defining bracket configurations
    used in shipbuilding.

    From 3.3.0 it extends CatalogueBracketParameters_T with the edge
    reinforcement data; the content model is unchanged from 3.2.0.
    """

    class Meta:
        name = "BracketParameters_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    flange_edge_reinforcement: None | FlangeEdgeReinforcement = field(
        default=None,
        metadata={
            "name": "FlangeEdgeReinforcement",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    has_edge_reinforcement: bool = field(
        default=False,
        metadata={
            "name": "hasEdgeReinforcement",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )
    reinforcement_type: None | ReinforcementTypeValue = field(
        default=None,
        metadata={
            "name": "reinforcementType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CatalogueBracketParameters(CatalogueBracketParametersT):
    """
    Parameters of a catalogue bracket: the bracket parameters without edge
    reinforcement data.

    In catalogue space UDirection = (1, 0, 0), VDirection = (0, 1, 0) and
    Origin = (0, 0, 0) by convention. Substitution by an extended type
    (e.g. xsi:type="ocx:BracketParameters_T") is blocked, so catalogue
    brackets cannot carry edge reinforcement. Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CellBoundary(CellBoundaryT):
    """
    The reference to a structural part making up one Cell boundary: a
    Panel, Plate, Stiffener, EdgeReinforcement or Pillar.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CrossFlow(IdBaseT):
    """
    Concept to specify cross flow between Cells making up a Compartment.

    This enables the modelling of cells that are not adjacent but are
    connected by a piping system and part of the same Compartment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    cell_connection: CellConnection = field(
        metadata={
            "name": "CellConnection",
            "type": "Element",
        }
    )


@dataclass(slots=True, kw_only=True)
class DescriptionBaseT(IdBaseT):
    """
    Abstract base element for all elements that need to carry a
    description.

    Attributes:
        description:
        name: An optional descriptive or display name.
    """

    class Meta:
        name = "DescriptionBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    description: None | Description = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    name: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class DoubleBracket(DoubleBracketT):
    """
    A double bracket type connection.

    The reference to a connected bracket part of a ConnectionConfiguration.
    For a double bracket connection type, two references must be provided.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EdgeCurveRef(EdgeCurveRefT):
    """
    A reference to a Panel, Plate or bracket boundary curve.

    Used as landing curve for a faceplate or edge reinforcement stiffener.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EdgeReinforcementRef(EdgeReinforcementRefT):
    """
    A reference to a structure EdgeReinforcement instance.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class GridRefT(GuidboundedRefT):
    """
    Type definition.

    Attributes:
        offset:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "GridRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    offset: None | Offset = field(
        default=None,
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_REFERENCE_PLANE,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class IdBase(IdBaseT):
    """
    Abstract base element for all elements which need to carry an ID.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NamedEntityT(IdBaseT):
    """
    Abstract base element for all elements that need to carry a mandatory
    name.

    Attributes:
        description:
        name: A mandatory descriptive or display name.
    """

    class Meta:
        name = "NamedEntity_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    description: None | Description = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class OccurrenceT(IdBaseT):
    """
    Type Definition.

    Attributes:
        connected_bracket_ref:
        str_edge_reinforcement_ref:
        pillar_ref:
        lug_plate_ref:
        bracket_ref:
        plate_ref:
        str_seam_ref:
        str_stiffener_ref:
        hole_contour_ref:
        name: The name of the node
        type_value: The design/product view type
    """

    class Meta:
        name = "Occurrence_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    connected_bracket_ref: list[ConnectedBracketRef] = field(
        default_factory=list,
        metadata={
            "name": "ConnectedBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    str_edge_reinforcement_ref: list[StrEdgeReinforcementRef] = field(
        default_factory=list,
        metadata={
            "name": "StrEdgeReinforcementRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    pillar_ref: list[PillarRef] = field(
        default_factory=list,
        metadata={
            "name": "PillarRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lug_plate_ref: list[LugPlateRef] = field(
        default_factory=list,
        metadata={
            "name": "LugPlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket_ref: list[BracketRef] = field(
        default_factory=list,
        metadata={
            "name": "BracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    plate_ref: list[PlateRef] = field(
        default_factory=list,
        metadata={
            "name": "PlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    str_seam_ref: list[StrSeamRef] = field(
        default_factory=list,
        metadata={
            "name": "StrSeamRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    str_stiffener_ref: list[StrStiffenerRef] = field(
        default_factory=list,
        metadata={
            "name": "StrStiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    hole_contour_ref: list[HoleContourRef] = field(
        default_factory=list,
        metadata={
            "name": "HoleContourRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    type_value: None | str = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class PanelRefT(GuidboundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "PanelRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_PANEL,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class SeamRefT(GuidboundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "SeamRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_SEAM,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class SingleBracket(SingleBracketT):
    """
    Double bracket connection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SlotParameters(SlotParametersT):
    """
    Parameters of a slot (cut-out) typically used in shipbuilding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StiffenerRefT(GuidboundedRefT):
    """
    Type definition.

    Attributes:
        ref_type: Allowable OCX types which can be referenced using the
            ocxItemPtr.
    """

    class Meta:
        name = "StiffenerRef_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_type: RefTypeValue = field(
        init=False,
        default=RefTypeValue.OCX_STIFFENER,
        metadata={
            "name": "refType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "required": True,
        },
    )


@dataclass(slots=True, kw_only=True)
class SurfaceRef(SurfaceRefT):
    """
    The reference to a Surface geometry which is shared between more than
    one part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebStiffener(WebStiffenerT):
    """
    Connection configuration with one web stiffener with a single bracket
    connection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebStiffenerWithDoubleBracket(WebStiffenerWithDoubleBracketT):
    """
    Web stiffener with double bracket connection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class WebStiffenerWithSingleBracket(WebStiffenerWithSingleBracketT):
    """
    Connection configuration with one web stiffener with a single bracket
    connection.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Unit(UnitType):
    """
    Element for describing units.

    Use in containers UnitSet or directly incorporate into a host schema.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class BracketParameters(BracketParametersT):
    """
    Bracket parameters necessary for the verification by the society.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DescriptionBase(DescriptionBaseT):
    """
    Abstract base element for all elements that need to carry a
    description.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EndCutT(DescriptionBaseT):
    """
    Type definition of stiffener end cut parameters.

    Attributes:
        cutback_distance:
        web_cut_back_angle:
        web_nose_height:
        flange_cut_back_angle:
        flange_nose_height:
        feature_cope: Cope features of the end cut. Cardinality raised
            from 0..1 to 0..n in 3.3.0.
        symmetric_flange: The end cut is symmetrical.
        sniped: The stiffener is sniped. DEPRECATED since 3.3.0: the
            presence of the EndCut parameters defines the snipe. Will be
            removed in 4.0.0.
    """

    class Meta:
        name = "EndCut_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    cutback_distance: CutbackDistance = field(
        metadata={
            "name": "CutbackDistance",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_cut_back_angle: WebCutBackAngle = field(
        metadata={
            "name": "WebCutBackAngle",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    web_nose_height: None | WebNoseHeight = field(
        default=None,
        metadata={
            "name": "WebNoseHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    flange_cut_back_angle: None | FlangeCutBackAngle = field(
        default=None,
        metadata={
            "name": "FlangeCutBackAngle",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    flange_nose_height: None | FlangeNoseHeight = field(
        default=None,
        metadata={
            "name": "FlangeNoseHeight",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    feature_cope: list[FeatureCope] = field(
        default_factory=list,
        metadata={
            "name": "FeatureCope",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    symmetric_flange: bool = field(
        default=False,
        metadata={
            "name": "symmetricFlange",
            "type": "Attribute",
        },
    )
    sniped: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class EntityBaseT(DescriptionBaseT):
    """
    Abstract base type from which all structural parts (Panel, Plate, Seam,
    ...) are derived.

    Attributes:
        guidref: A globally unique ID referring to an entity in the
            sending application.
    """

    class Meta:
        name = "EntityBase_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    guidref: str = field(
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        }
    )


@dataclass(slots=True, kw_only=True)
class GeometryRepresentationT(DescriptionBaseT):
    """
    Type definition of the abstract base class for all structural geometry
    definitions.
    """

    class Meta:
        name = "GeometryRepresentation_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class GridRef(GridRefT):
    """
    An element that makes a reference to a grid definition.

    An offset along the grid reference normal vector can be given.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MetallicMaterialT(NamedEntityT):
    """
    Type definition of metallic material.
    """

    class Meta:
        name = "MetallicMaterial_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    density: Density = field(
        metadata={
            "name": "Density",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    youngs_modulus: YoungsModulus = field(
        metadata={
            "name": "YoungsModulus",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    poisson_ratio: PoissonRatio = field(
        metadata={
            "name": "PoissonRatio",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    thermal_expansion_coefficient: None | ThermalExpansionCoefficient = field(
        default=None,
        metadata={
            "name": "ThermalExpansionCoefficient",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class Occurrence(OccurrenceT):
    """
    An occurrence in a DesignView is a reference to a physical part in the
    model.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PanelRef(PanelRefT):
    """
    The reference to a connected Plate.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ParametricHole2DT(DescriptionBaseT):
    """
    Type definition of a set of parametric hole definitions.
    """

    class Meta:
        name = "ParametricHole2D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PenetratingObjectT:
    """
    Type definition of a penetrated structural object.

    Attributes:
        plate_ref: Reference to a penetrated Plate.
        slot_parameters:
    """

    class Meta:
        name = "PenetratingObject_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    plate_ref: PlateRef = field(
        metadata={
            "name": "PlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    slot_parameters: SlotParameters = field(
        metadata={
            "name": "SlotParameters",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class ProcessLayerT(DescriptionBaseT):
    """
    Type definition for the ProcessLayer.
    """

    class Meta:
        name = "ProcessLayer_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SeamRef(SeamRefT):
    """
    The reference to a connected Plate.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StiffenerRef(StiffenerRefT):
    """
    A reference to a Stiffener.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnitSetType:
    """
    Type for the unit container.

    Attributes:
        unit: Element for describing units. Use in containers UnitSet or
            directly incorporate into a host schema.
    """

    class Meta:
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    unit: list[Unit] = field(
        default_factory=list,
        metadata={
            "name": "Unit",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class AluminiumT(MetallicMaterialT):
    """
    Attributes:
        unwelded_yield_strength:
        welded_yield_strength:
        unwelded_tensile_strength:
        welded_tensile_strength:
        alloy_designation: The alloy according to e.g. the International
            Alloy Designation System (AA)
        standard_reference: A reference to the associated alloy
            standard.
    """

    class Meta:
        name = "Aluminium_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    unwelded_yield_strength: UnweldedYieldStrength = field(
        metadata={
            "name": "UnweldedYieldStrength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    welded_yield_strength: WeldedYieldStrength = field(
        metadata={
            "name": "WeldedYieldStrength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    unwelded_tensile_strength: UnweldedTensileStrength = field(
        metadata={
            "name": "UnweldedTensileStrength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    welded_tensile_strength: WeldedTensileStrength = field(
        metadata={
            "name": "WeldedTensileStrength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    alloy_designation: str = field(
        metadata={
            "name": "alloyDesignation",
            "type": "Attribute",
        }
    )
    standard_reference: None | object = field(
        default=None,
        metadata={
            "name": "standardReference",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CellT(GeometryRepresentationT):
    """
    Type definition of the structural concept of a cell defining a part of
    a compartment (physical space).
    """

    class Meta:
        name = "Cell_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    cell_boundary: list[CellBoundary] = field(
        default_factory=list,
        metadata={
            "name": "CellBoundary",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class ConnectionConfigurationT(DescriptionBaseT):
    """
    Type definition of the structural concept defining end configurations
    for stiffeners used in shipbuilding.

    Attributes:
        single_bracket: A single bracket connection type at the position
            of the end configuration.
        double_bracket: A double bracket connection type at the position
            of the end configuration.
        web_stiffener: Web stiffener at the position of the end
            configuration.
        web_stiffener_with_single_bracket: Web stiffener with single
            bracket connection at the position of the end configuration.
        web_stiffener_with_double_bracket: A web stiffener with double
            bracket connection at the position of the end configuration.
        plate_ref: The reference to a connected Plate at this end
            configuration.
        pillar_ref: The reference to a connected Member (Pillar) at this
            end configuration.
        stiffener_ref: The reference to the connected Stiffener at this
            end configuration.
        bracket_ref:
        point3_d: The logical geometric position of the end
            configuration at the stiffener's end.
    """

    class Meta:
        name = "ConnectionConfiguration_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    single_bracket: None | SingleBracket = field(
        default=None,
        metadata={
            "name": "SingleBracket",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    double_bracket: None | DoubleBracket = field(
        default=None,
        metadata={
            "name": "DoubleBracket",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    web_stiffener: None | WebStiffener = field(
        default=None,
        metadata={
            "name": "WebStiffener",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    web_stiffener_with_single_bracket: None | WebStiffenerWithSingleBracket = (
        field(
            default=None,
            metadata={
                "name": "WebStiffenerWithSingleBracket",
                "type": "Element",
                "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            },
        )
    )
    web_stiffener_with_double_bracket: None | WebStiffenerWithDoubleBracket = (
        field(
            default=None,
            metadata={
                "name": "WebStiffenerWithDoubleBracket",
                "type": "Element",
                "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            },
        )
    )
    plate_ref: None | PlateRef = field(
        default=None,
        metadata={
            "name": "PlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    pillar_ref: None | PillarRef = field(
        default=None,
        metadata={
            "name": "PillarRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffener_ref: None | StiffenerRef = field(
        default=None,
        metadata={
            "name": "StiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket_ref: None | BracketRef = field(
        default=None,
        metadata={
            "name": "BracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    point3_d: Point3D = field(
        metadata={
            "name": "Point3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Curve3DT(GeometryRepresentationT):
    """
    Type definition of the abstract base class for any 3D curve.

    Attributes:
        curve_length:
        is2_d: Set to True if the Curve3D is given in 2D space.
    """

    class Meta:
        name = "Curve3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    curve_length: CurveLength = field(
        metadata={
            "name": "CurveLength",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    is2_d: bool = field(
        default=False,
        metadata={
            "name": "is2D",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class EllipseT(ParametricHole2DT):
    """
    Type definition of a parametric Ellipse.

    Attributes:
        height: The height of the ellipse (extent along the hole local v
            axis).
        width: The width of the ellipse (extent along the hole local u
            axis).
        major_diameter:
        minor_diameter:
    """

    class Meta:
        name = "Ellipse_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: None | Height = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    width: None | Width = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    major_diameter: None | MajorDiameter = field(
        default=None,
        metadata={
            "name": "MajorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    minor_diameter: None | MinorDiameter = field(
        default=None,
        metadata={
            "name": "MinorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class EndCutEnd1(EndCutT):
    """
    The stiffener end cut detailing.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EndCutEnd2(EndCutT):
    """
    Stiffener end cut detailing at end 2.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EntityBase(EntityBaseT):
    """
    Abstract base element for all structural parts (Panel, Plate, Seam
    ...).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EquipmentT(EntityBaseT):
    """
    Type definition of the Equipment element.
    """

    class Meta:
        name = "Equipment_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    external_geometry_ref: None | ExternalGeometryRef = field(
        default=None,
        metadata={
            "name": "ExternalGeometryRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class FormT(EntityBaseT):
    """
    Abstract base type definition of the Form element.
    """

    class Meta:
        name = "Form_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    distance_tolerance: DistanceTolerance = field(
        metadata={
            "name": "DistanceTolerance",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    angle_tolerance: AngleTolerance = field(
        metadata={
            "name": "AngleTolerance",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class GeometryRepresentation(GeometryRepresentationT):
    """
    Abstract base class for all structural geometry definitions.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Hole2DcontourT(GeometryRepresentationT):
    """
    Type definition of Parametric or curve based 2D contours.
    """

    class Meta:
        name = "Hole2DContour_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    hole_ref: HoleRef = field(
        metadata={
            "name": "HoleRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    transformation: Transformation = field(
        metadata={
            "name": "Transformation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class MetallicMaterial(MetallicMaterialT):
    """
    Metallic material types.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OccurrenceGroupT(IdBaseT):
    """
    Type definition.

    Attributes:
        occurrence:
        occurrence_group:
        name: The name of the node.
        type_value: The occurrence group design/product view type
    """

    class Meta:
        name = "OccurrenceGroup_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    occurrence: list[Occurrence] = field(
        default_factory=list,
        metadata={
            "name": "Occurrence",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    occurrence_group: list[OccurrenceGroup] = field(
        default_factory=list,
        metadata={
            "name": "OccurrenceGroup",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    type_value: None | str = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class ParametricCircleT(ParametricHole2DT):
    """
    Type definition of the parametric circle in u-v space defined by a
    diameter.
    """

    class Meta:
        name = "ParametricCircle_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    diameter: Diameter = field(
        metadata={
            "name": "Diameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class ParametricHole2D(ParametricHole2DT):
    """
    A set of parametric hole definitions in u-v space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ProcessLayer(ProcessLayerT):
    """
    Abstract element which can hold any process related business
    information. (To be designed).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RadialCylinderT(EntityBaseT):
    """
    Cylindrical reference system.
    """

    class Meta:
        name = "RadialCylinder_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    radius: Radius = field(
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class RectangularHoleT(ParametricHole2DT):
    """
    Type definition of a rectangular hole with corner fillet radii.

    Attributes:
        height: The height of the hole.
        width: The width of the hole.
        fillet_radius: Corner fillet radius. If not given, the fillet
            radius is taken as 0.5*min(Height, Width), i.e. half of the
            smaller of Height and Width.
    """

    class Meta:
        name = "RectangularHole_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    fillet_radius: None | FilletRadius = field(
        default=None,
        metadata={
            "name": "FilletRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class RectangularMickeyMouseEarsT(ParametricHole2DT):
    """
    A hole where the two circular parts have unequal radii.

    Attributes:
        height: The height of the hole.
        width: The width of the hole.
        radius: The radius of the Mickey Mouse ear.
        displacement:
    """

    class Meta:
        name = "RectangularMickeyMouseEars_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    radius: Radius = field(
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    displacement: None | Displacement = field(
        default=None,
        metadata={
            "name": "Displacement",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class RefPlaneT(EntityBaseT):
    """
    Type definition of a reference plane used to define unbounded planar
    geometry.

    Attributes:
        reference_location: The location of the plane on the reference
            axis.
        display_grid:
    """

    class Meta:
        name = "RefPlane_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    reference_location: ReferenceLocation = field(
        metadata={
            "name": "ReferenceLocation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    display_grid: bool = field(
        metadata={
            "name": "displayGrid",
            "type": "Attribute",
        }
    )


@dataclass(slots=True, kw_only=True)
class SteelT(MetallicMaterialT):
    """
    Type definition of a Material with physical properties.
    """

    class Meta:
        name = "Steel_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    yield_stress: YieldStress = field(
        metadata={
            "name": "YieldStress",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    ultimate_stress: UltimateStress = field(
        metadata={
            "name": "UltimateStress",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    grade: GradeValue = field(
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class StructurePartT(EntityBaseT):
    """
    Type definition of the abstract base class for structure objects
    representing structure concepts.
    """

    class Meta:
        name = "StructurePart_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    mass_properties: MassProperties = field(
        metadata={
            "name": "MassProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    external_geometry_ref: None | ExternalGeometryRef = field(
        default=None,
        metadata={
            "name": "ExternalGeometryRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SuperEllipticalT(ParametricHole2DT):
    """
    Type definition of a super-elliptical hole.

    It can also describe a true ellipse.

    Attributes:
        major_diameter: The ellipse major diameter (= 2a).
        minor_diameter: The ellipse minor diameter (= 2b).
        exponent: The exponent of the super ellipse equation. If e=2.5
            the result is a super ellipse while e=2.0 results in a
            normal ellipse.
    """

    class Meta:
        name = "SuperElliptical_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    major_diameter: MajorDiameter = field(
        metadata={
            "name": "MajorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    minor_diameter: MinorDiameter = field(
        metadata={
            "name": "MinorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    exponent: float = field(
        default=2.0,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class SymmetricalHoleT(ParametricHole2DT):
    """
    Type definition of a hole made of two semicircles connected by two
    straight lines.

    Attributes:
        height: The height of the hole.
        width: The width of the hole.
    """

    class Meta:
        name = "SymmetricalHole_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    width: Width = field(
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class UnitSet(UnitSetType):
    """
    Container for units.

    Use in UnitsML container or directly incorporate into a host schema.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class Aluminium(AluminiumT):
    """
    High-strength, corrosion-resistant alloy commonly used in marine,
    aerospace, and structural applications.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Cell(CellT):
    """
    Structural concept of a cell defining a closed volume which is part of
    a compartment (physical space).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Circle3DT(Curve3DT):
    """
    Type definition of a circle in 3D space.

    Attributes:
        diameter: The circle diameter.
        center: The centre of the circle.
        normal: The normal vector of the circle plane.
    """

    class Meta:
        name = "Circle3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    diameter: Diameter = field(
        metadata={
            "name": "Diameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    center: Center = field(
        metadata={
            "name": "Center",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    normal: Normal = field(
        metadata={
            "name": "Normal",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class CircumArc3DT(Curve3DT):
    """
    Type definition of a 3D Line/Arc representation defined by three points
    in 3D space.
    """

    class Meta:
        name = "CircumArc3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    start_point: StartPoint = field(
        metadata={
            "name": "StartPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    intermediate_point: IntermediatePoint = field(
        metadata={
            "name": "IntermediatePoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    end_point: EndPoint = field(
        metadata={
            "name": "EndPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class CircumCircle3DT(Curve3DT):
    """
    Type definition of a circle in 3D space defined by a circumscribed
    position of 3 points.
    """

    class Meta:
        name = "CircumCircle3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    positions: Positions = field(
        metadata={
            "name": "Positions",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class ConnectionConfiguration(ConnectionConfigurationT):
    """
    The structural concept defining the end configurations for stiffeners
    used in shipbuilding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Curve3D(Curve3DT):
    """
    Abstract base class for any 3D curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Ellipse(EllipseT):
    """
    An elliptical hole.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Ellipse3DT(Curve3DT):
    """
    Type definition of an ellipse in 3D space.

    Attributes:
        center: The centre of the ellipse.
        major_diameter: The ellipse major diameter. It is expected that
            MajorDiameter &gt;= MinorDiameter.
        minor_diameter: The diameter of the ellipse on the minor axis.
        major_axis:
        minor_axis: Definition of the ellipse minor axis direction. The
            minor axis is the cross product of the normal and the major
            axis.
        normal: The normal vector of the ellipse plane.
    """

    class Meta:
        name = "Ellipse3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    center: Center = field(
        metadata={
            "name": "Center",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    major_diameter: MajorDiameter = field(
        metadata={
            "name": "MajorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    minor_diameter: MinorDiameter = field(
        metadata={
            "name": "MinorDiameter",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    major_axis: MajorAxis = field(
        metadata={
            "name": "MajorAxis",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    minor_axis: MinorAxis = field(
        metadata={
            "name": "MinorAxis",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    normal: None | Normal = field(
        default=None,
        metadata={
            "name": "Normal",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Equipment(EquipmentT):
    """
    Placeholder for future equipment support (To be designed).
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Form(FormT):
    """
    Abstract base class for object describing geometry and topology.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Hole2Dcontour(Hole2DcontourT):
    """
    An instantiated hole defined by a reference to a hole-shape and a
    transformation.

    Best practice: give a GUIDRef if the contour is referenced by a
    HoleContourRef, where GUIDRef is required.
    """

    class Meta:
        name = "Hole2DContour"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Line3DT(Curve3DT):
    """
    Type definition of a straight line defined by two points.
    """

    class Meta:
        name = "Line3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    start_point: StartPoint = field(
        metadata={
            "name": "StartPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    end_point: EndPoint = field(
        metadata={
            "name": "EndPoint",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class MemberT(StructurePartT):
    """
    Abstract type definition for the Member element.
    """

    class Meta:
        name = "Member_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Nurbs3DT(Curve3DT):
    """
    Type definition of a Non-uniform rational basis spline (NURBS) curve
    defined by a set of 3D control points.
    """

    class Meta:
        name = "NURBS3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    nurbsproperties: Nurbsproperties = field(
        metadata={
            "name": "NURBSproperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    knot_vector: KnotVector = field(
        metadata={
            "name": "KnotVector",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    control_pt_list: ControlPtList = field(
        metadata={
            "name": "ControlPtList",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class OccurrenceGroup(OccurrenceGroupT):
    """
    A grouping of occurrences.

    Can also contain other OccurrenceGroup to form a nested level of
    groups.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ParametricCircle(ParametricCircleT):
    """
    A parametric circle in u-v space defined by a diameter.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PenetrationT(ConnectionConfigurationT):
    """
    Type definition of Structural concept of stiffener penetration
    configurations typically used in shipbuilding.

    Attributes:
        slot_parameters:
        tightness: The tightness type of the penetration.
    """

    class Meta:
        name = "Penetration_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    slot_parameters: None | SlotParameters = field(
        default=None,
        metadata={
            "name": "SlotParameters",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    tightness: None | TightnessValue = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class PolyLine3DT(Curve3DT):
    """
    Type definition of a 3D curve defined by a list of 3D points composing
    a list of linear segments.

    Attributes:
        point3_d:
        is_closed: If set to true, the PolyLine3D forms a closed
            contour. The default is false.
    """

    class Meta:
        name = "PolyLine3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    point3_d: list[Point3D] = field(
        default_factory=list,
        metadata={
            "name": "Point3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 2,
        },
    )
    is_closed: None | bool = field(
        default=None,
        metadata={
            "name": "isClosed",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class RadialCylinder(RadialCylinderT):
    """
    Cylindrical reference system.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RectangularHole(RectangularHoleT):
    """
    A rectangular hole in u-v space with corner fillets of equal radii.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RectangularMickeyMouseEars(RectangularMickeyMouseEarsT):
    """
    A rectangular hole with corner radii in the form of Mickey Mouse ears.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RefPlane(RefPlaneT):
    """
    A reference plane used to define unbounded planar geometry.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SlotContour(Hole2DcontourT):
    """
    An optional contour for the detailed slot shape given as a reference to
    a catalogue shape with a transformation.

    DEPRECATED since 3.3.0, use Hole2DContour. Will be removed in 4.0.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Steel(SteelT):
    """
    Physical properties of a material.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SuperElliptical(SuperEllipticalT):
    """
    A super-elliptical hole.

    It can also describe a true ellipse. DEPRECATED since 3.3.0, use
    Ellipse or a general hole contour. Will be removed in 4.0.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SymmetricalHole(SymmetricalHoleT):
    """
    A hole made of two semicircles connected by two straight lines.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnitsMltype:
    """
    ComplexType for the root element of an UnitsML document.
    """

    class Meta:
        name = "UnitsMLType"
        target_namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )

    unit_set: None | UnitSet = field(
        default=None,
        metadata={
            "name": "UnitSet",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        },
    )
    dimension_set: None | DimensionSet = field(
        default=None,
        metadata={
            "name": "DimensionSet",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        },
    )


@dataclass(slots=True, kw_only=True)
class Circle3D(Circle3DT):
    """
    A circle in 3D space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CircumArc3D(CircumArc3DT):
    """
    3D Line/Arc representation.

    Represents a semicircle uniquely defined by three points in 3D space
    given by the start position, intermediate position and the end
    position.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CircumCircle3D(CircumCircle3DT):
    """
    Definition of a circle in 3D space by a circum-circle of 3 points.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CylindricalAxesT:
    """
    Cylindrical reference system.
    """

    class Meta:
        name = "CylindricalAxes_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    radial_cylinder: list[RadialCylinder] = field(
        default_factory=list,
        metadata={
            "name": "RadialCylinder",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class DesignViewT(DescriptionBaseT):
    """
    Type definition.
    """

    class Meta:
        name = "DesignView_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    vessel_ref: VesselRef = field(
        metadata={
            "name": "VesselRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    occurrence_group: list[OccurrenceGroup] = field(
        default_factory=list,
        metadata={
            "name": "OccurrenceGroup",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    occurrence: list[Occurrence] = field(
        default_factory=list,
        metadata={
            "name": "Occurrence",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Ellipse3D(Ellipse3DT):
    """
    An ellipse in 3D space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class EquipmentsT(EntityBaseT):
    """
    Type definition.
    """

    class Meta:
        name = "Equipments_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    equipment: list[Equipment] = field(
        default_factory=list,
        metadata={
            "name": "Equipment",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class Line3D(Line3DT):
    """
    A straight line defined by two points.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MaterialCatalogueT(DescriptionBaseT):
    """
    Type definition of the material types used and their properties
    recognised by the Society.
    """

    class Meta:
        name = "MaterialCatalogue_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    aluminium: list[Aluminium] = field(
        default_factory=list,
        metadata={
            "name": "Aluminium",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    steel: list[Steel] = field(
        default_factory=list,
        metadata={
            "name": "Steel",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Member(MemberT):
    """
    Abstract element describing structure concept parts like columns,
    pillars, beams ...
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Nurbs3D(Nurbs3DT):
    """
    Non-uniform rational B-spline (NURBS) curve definition.
    """

    class Meta:
        name = "NURBS3D"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Penetration(PenetrationT):
    """
    Structural concept of stiffener penetration configurations typically
    used in shipbuilding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PhysicalSpaceT(EntityBaseT):
    """
    Type definition of the concept of a physical compartment representing a
    closed volume (space) defined by enclosing structure panels.

    Attributes:
        compartment_properties:
        cell:
        cross_flow: Specify cross flow between Cells making up a
            Compartment. This enables the modelling of cells that are
            not adjacent, but are connected by a piping system and part
            of the same Compartment.
        external_geometry_ref:
        bulk_cargo:
        liquid_cargo:
        unit_cargo:
        compartment_purpose:
        user_defined_purpose:
    """

    class Meta:
        name = "PhysicalSpace_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    compartment_properties: CompartmentProperties = field(
        metadata={
            "name": "CompartmentProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    cell: list[Cell] = field(
        default_factory=list,
        metadata={
            "name": "Cell",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    cross_flow: list[CrossFlow] = field(
        default_factory=list,
        metadata={
            "name": "CrossFlow",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    external_geometry_ref: None | ExternalGeometryRef = field(
        default=None,
        metadata={
            "name": "ExternalGeometryRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulk_cargo: None | BulkCargo = field(
        default=None,
        metadata={
            "name": "BulkCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    liquid_cargo: None | LiquidCargo = field(
        default=None,
        metadata={
            "name": "LiquidCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    unit_cargo: None | UnitCargo = field(
        default=None,
        metadata={
            "name": "UnitCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    compartment_purpose: CompartmentPurposeValue = field(
        metadata={
            "name": "compartmentPurpose",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    user_defined_purpose: None | str = field(
        default=None,
        metadata={
            "name": "userDefinedPurpose",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class PolyLine3D(PolyLine3DT):
    """
    A list of 3D points defining a sequence of linear segments.

    Repeat the first position at the end of the last line segment to form a
    closed contour.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class RefPlanesT(ReferencePlaneT):
    """
    Frame table position definition.

    Attributes:
        ref_plane:
        is_main_system: True if this is the main reference system
            definition.
    """

    class Meta:
        name = "RefPlanes_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ref_plane: list[RefPlane] = field(
        default_factory=list,
        metadata={
            "name": "RefPlane",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    is_main_system: bool = field(
        default=True,
        metadata={
            "name": "isMainSystem",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class UnitsMl(UnitsMltype):
    """
    Container for UnitsML units, quantities, and prefixes.
    """

    class Meta:
        name = "UnitsML"
        namespace = (
            "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18"
        )


@dataclass(slots=True, kw_only=True)
class CompositeCurve3DT(Curve3DT):
    """
    Type definition of a composite curve composed of a collection of
    Line3D, CircumArc3D and/or NURBS segments.
    """

    class Meta:
        name = "CompositeCurve3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    poly_line3_d: list[PolyLine3D] = field(
        default_factory=list,
        metadata={
            "name": "PolyLine3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    line3_d: list[Line3D] = field(
        default_factory=list,
        metadata={
            "name": "Line3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbs3_d: list[Nurbs3D] = field(
        default_factory=list,
        metadata={
            "name": "NURBS3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circum_arc3_d: list[CircumArc3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumArc3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CylindricalAxes(CylindricalAxesT):
    """
    Cylindrical reference system.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class DesignView(DesignViewT):
    """
    A manifestation of some or all the components in the exporting
    application that contains configuration information for the parts it
    includes.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Equipments(EquipmentsT):
    """
    Container for equipment.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class MaterialCatalogue(MaterialCatalogueT):
    """
    The material types used and their properties recognised by the Society.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PhysicalSpace(PhysicalSpaceT):
    """
    The concept of a physical compartment representing a closed volume
    (space) defined by enclosing structure panels.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class XrefPlanes(RefPlanesT):
    """
    A collection of Y-Z planes used as object limits.

    Can also be used to create a frame table definition for display
    purposes. The exporting application will then have to provide all grid
    positions.

    Attributes:
        distance_to_ap:
        is_reversed: For most vessels the X reference positions are
            given aft to forward which is the default. Set
            isReversed=true if the frame positions are given from fore
            to aft (normally this is the case for naval vessels).
    """

    class Meta:
        name = "XRefPlanes"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    distance_to_ap: None | DistanceToAp = field(
        default=None,
        metadata={
            "name": "DistanceToAP",
            "type": "Element",
        },
    )
    is_reversed: bool = field(
        default=False,
        metadata={
            "name": "isReversed",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class YrefPlanes(RefPlanesT):
    """
    A collection of X-Z planes used as object limits.

    Can also be used to create a frame table definition for display
    purposes. The exporting application will then have to provide all grid
    positions.
    """

    class Meta:
        name = "YRefPlanes"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ZrefPlanes(RefPlanesT):
    """
    A collection of X-Y planes used as object limits.

    Can also be used to create a frame table definition for display
    purposes. The exporting application will then have to provide all grid
    positions.
    """

    class Meta:
        name = "ZRefPlanes"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CompositeCurve3D(CompositeCurve3DT):
    """
    The concept of a composite curve composed of a collection of Line3D,
    CircumArc3D and/or NURBS segments.

    Curves are sorted end to end and have C0 continuity across each segment
    in the CompositeCurve3D definition.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CoordinateSystemT(EntityBaseT):
    """
    Type definition of the vessel coordinate system: a right-handed
    orthogonal Cartesian coordinate system.

    Attributes:
        xref_planes:
        yref_planes:
        zref_planes:
        local_cartesian:
        is_global: If set to true, the coordinate system is the global
            world coordinate frame with right-handed convention. This is
            the default.
    """

    class Meta:
        name = "CoordinateSystem_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    xref_planes: XrefPlanes = field(
        metadata={
            "name": "XRefPlanes",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    yref_planes: None | YrefPlanes = field(
        default=None,
        metadata={
            "name": "YRefPlanes",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    zref_planes: None | ZrefPlanes = field(
        default=None,
        metadata={
            "name": "ZRefPlanes",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    local_cartesian: None | LocalCartesian = field(
        default=None,
        metadata={
            "name": "LocalCartesian",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    is_global: bool = field(
        default=True,
        metadata={
            "name": "isGlobal",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class SweepCurve(CompositeCurve3DT):
    """
    The sweep direction and extent is defined by a general 3D sweep curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BaseCurveT(Curve3DT):
    class Meta:
        name = "BaseCurve_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    circum_arc3_d: list[CircumArc3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumArc3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbs3_d: list[Nurbs3D] = field(
        default_factory=list,
        metadata={
            "name": "NURBS3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    composite_curve3_d: list[CompositeCurve3D] = field(
        default_factory=list,
        metadata={
            "name": "CompositeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    line3_d: list[Line3D] = field(
        default_factory=list,
        metadata={
            "name": "Line3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    poly_line3_d: list[PolyLine3D] = field(
        default_factory=list,
        metadata={
            "name": "PolyLine3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circum_circle3_d: list[CircumCircle3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumCircle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ellipse3_d: list[Ellipse3D] = field(
        default_factory=list,
        metadata={
            "name": "Ellipse3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circle3_d: list[Circle3D] = field(
        default_factory=list,
        metadata={
            "name": "Circle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Contour3DT:
    """
    The geometry of a closed contour limiting a surface, represented by a
    set of trim curves or a closed curve primitive.

    The contour curve must form a closed curve.
    """

    class Meta:
        name = "Contour3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    circum_arc3_d: list[CircumArc3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumArc3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbs3_d: list[Nurbs3D] = field(
        default_factory=list,
        metadata={
            "name": "NURBS3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    composite_curve3_d: list[CompositeCurve3D] = field(
        default_factory=list,
        metadata={
            "name": "CompositeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    line3_d: list[Line3D] = field(
        default_factory=list,
        metadata={
            "name": "Line3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    poly_line3_d: list[PolyLine3D] = field(
        default_factory=list,
        metadata={
            "name": "PolyLine3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circum_circle3_d: list[CircumCircle3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumCircle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ellipse3_d: list[Ellipse3D] = field(
        default_factory=list,
        metadata={
            "name": "Ellipse3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circle3_d: list[Circle3D] = field(
        default_factory=list,
        metadata={
            "name": "Circle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CoordinateSystem(CoordinateSystemT):
    """
    A right-handed orthogonal Cartesian coordinate system.

    Used to define the vessel coordinate system definition, either in world
    coordinates (mandatory) or as additional local systems if necessary.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FreeEdgeCurve3DT(Curve3DT):
    """
    The type definition of a free edge defined by a collection of
    non-closed Curve3D types.

    Attributes:
        circum_arc3_d:
        nurbs3_d:
        composite_curve3_d:
        line3_d:
        poly_line3_d:
        circum_circle3_d:
        ellipse3_d:
        circle3_d:
        is_uvspace: Default is "false". Set this attribute to true if
            the FreeEdgeCurve is represented by coordinates in the UV
            space. This should only be used when a FreeEdgeCurve is used
            to trim NURBS surface patches where the trim curve is only
            used to trim the underlying surface. When the curve is given
            in UV space, the X,Y point coordinates are replaced with the
            U,V coordinates. In this case the Z coordinate should be set
            to zero. The Z coordinate will not be used by the importing
            application.
    """

    class Meta:
        name = "FreeEdgeCurve3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    circum_arc3_d: list[CircumArc3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumArc3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbs3_d: list[Nurbs3D] = field(
        default_factory=list,
        metadata={
            "name": "NURBS3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    composite_curve3_d: list[CompositeCurve3D] = field(
        default_factory=list,
        metadata={
            "name": "CompositeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    line3_d: list[Line3D] = field(
        default_factory=list,
        metadata={
            "name": "Line3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    poly_line3_d: list[PolyLine3D] = field(
        default_factory=list,
        metadata={
            "name": "PolyLine3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circum_circle3_d: list[CircumCircle3D] = field(
        default_factory=list,
        metadata={
            "name": "CircumCircle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ellipse3_d: list[Ellipse3D] = field(
        default_factory=list,
        metadata={
            "name": "Ellipse3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    circle3_d: list[Circle3D] = field(
        default_factory=list,
        metadata={
            "name": "Circle3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    is_uvspace: bool = field(
        default=False,
        metadata={
            "name": "isUVSpace",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class TraceLineT:
    """
    The type definition of the stiffener TraceLine.
    """

    class Meta:
        name = "TraceLine_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    composite_curve3_d: CompositeCurve3D = field(
        metadata={
            "name": "CompositeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    edge_reinforcement_ref: None | EdgeReinforcementRef = field(
        default=None,
        metadata={
            "name": "EdgeReinforcementRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffener_ref: None | StiffenerRef = field(
        default=None,
        metadata={
            "name": "StiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    panel_ref: None | PanelRef = field(
        default=None,
        metadata={
            "name": "PanelRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    seam_ref: None | SeamRef = field(
        default=None,
        metadata={
            "name": "SeamRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    surface_ref: None | SurfaceRef = field(
        default=None,
        metadata={
            "name": "SurfaceRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    edge_curve_ref: None | EdgeCurveRef = field(
        default=None,
        metadata={
            "name": "EdgeCurveRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    grid_ref: None | GridRef = field(
        default=None,
        metadata={
            "name": "GridRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class BaseCurve(BaseCurveT):
    """
    The base curve defining an extruded surface when it is swept.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Contour(Contour3DT):
    """
    The contour of a surface or structure part.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class FaceBoundaryCurve(Contour3DT):
    """
    A collection of 3D curves making up a closed boundary.

    Attributes:
        is_uvspace: If set to True, the FaceBoundaryCurve is defined in
            the parametric UV space. The Point3D X and Y correspond to U
            and V, while the Z coordinate is disregarded. The default is
            False, i.e., the FaceBoundaryCurve is defined in 3D space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    is_uvspace: bool = field(
        default=False,
        metadata={
            "name": "isUVspace",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class FreeEdgeCurve3D(FreeEdgeCurve3DT):
    """
    A single Curve3D or a collection of continuous non-closed Curve3D types
    which are used to represent a free edge of a panel or plate in
    shipbuilding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class InnerContour(Contour3DT):
    """
    Any closed contour of an inner opening in a plate.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OuterContour(Contour3DT):
    """
    The geometry of the outer closed contour limiting a surface,
    represented by a set of trim curves or a closed curve primitive.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SectionInnerShape(Contour3DT):
    """
    Optional arbitrary inner section shape for hollow sections.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SectionOuterShape(Contour3DT):
    """
    An optional arbitrary contour representing the outer section shape.

    Used to display the section by extrusion of the section shape along the
    trace line.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class TraceLine(TraceLineT):
    """
    The landing curve on the moulded panel surface represented by any
    Curve3D type.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CatalogueBracketT(DescriptionBaseT):
    """
    Type definition of one standard bracket definition in the bracket
    catalogue.

    Attributes:
        catalogue_bracket_parameters:
        outer_contour: The bracket outer contour in 2D catalogue space
            (z = 0 plane).
        guidref:
        connection_kind: Classification of the bracket by the kind of
            objects it connects.
        customer_catalog_ref_name: Hook for mapping this catalogue entry
            to a vendor or project bracket catalogue entry.
    """

    class Meta:
        name = "CatalogueBracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    catalogue_bracket_parameters: CatalogueBracketParameters = field(
        metadata={
            "name": "CatalogueBracketParameters",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    outer_contour: OuterContour = field(
        metadata={
            "name": "OuterContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )
    connection_kind: None | CatalogueBracketTConnectionKind = field(
        default=None,
        metadata={
            "name": "connectionKind",
            "type": "Attribute",
        },
    )
    customer_catalog_ref_name: None | str = field(
        default=None,
        metadata={
            "name": "customerCatalogRefName",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CutByT:
    """
    Type definition of a structural concept defining a cut-out in a surface
    defined by a parametric hole or a set of generic trim curves.
    """

    class Meta:
        name = "CutBy_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    hole2_dcontour: list[Hole2Dcontour] = field(
        default_factory=list,
        metadata={
            "name": "Hole2DContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    inner_contour: list[InnerContour] = field(
        default_factory=list,
        metadata={
            "name": "InnerContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class EdgeReinforcementT(StructurePartT):
    class Meta:
        name = "EdgeReinforcement_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    section_ref: SectionRef = field(
        metadata={
            "name": "SectionRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    material_ref: MaterialRef = field(
        metadata={
            "name": "MaterialRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    inclination: list[Inclination] = field(
        default_factory=list,
        metadata={
            "name": "Inclination",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    edge_curve_ref: list[EdgeCurveRef] = field(
        default_factory=list,
        metadata={
            "name": "EdgeCurveRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    hole_contour_ref: list[HoleContourRef] = field(
        default_factory=list,
        metadata={
            "name": "HoleContourRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    grid_ref: list[GridRef] = field(
        default_factory=list,
        metadata={
            "name": "GridRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    trace_line: list[TraceLine] = field(
        default_factory=list,
        metadata={
            "name": "TraceLine",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    function_type: None | FunctionTypeValue = field(
        default=None,
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    orientation_rule: None | OrientationRuleValue = field(
        default=None,
        metadata={
            "name": "orientationRule",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Hole2DT(NamedEntityT):
    """
    Type definition for a 2D hole shape defined either by a choice of a
    parametric hole or a contour curve.
    """

    class Meta:
        name = "Hole2D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    ellipse: None | Ellipse = field(
        default=None,
        metadata={
            "name": "Ellipse",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    rectangular_mickey_mouse_ears: None | RectangularMickeyMouseEars = field(
        default=None,
        metadata={
            "name": "RectangularMickeyMouseEars",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    rectangular_hole: None | RectangularHole = field(
        default=None,
        metadata={
            "name": "RectangularHole",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    super_elliptical: None | SuperElliptical = field(
        default=None,
        metadata={
            "name": "SuperElliptical",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    symmetrical_hole: None | SymmetricalHole = field(
        default=None,
        metadata={
            "name": "SymmetricalHole",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    parametric_circle: None | ParametricCircle = field(
        default=None,
        metadata={
            "name": "ParametricCircle",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    contour: None | Contour = field(
        default=None,
        metadata={
            "name": "Contour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class LimitedByT:
    """
    Type definition of the LimitedBy (reference to limiting objects forming
    a closed contour of the parent element).

    Attributes:
        free_edge_curve3_d: Collection of non-closed Curve3D types. Used
            to represent a free edge to form a closed contour together
            with the limiting objects.
        edge_reinforcement_ref:
        stiffener_ref:
        panel_ref:
        seam_ref:
        surface_ref:
        edge_curve_ref:
        grid_ref:
    """

    class Meta:
        name = "LimitedBy_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    free_edge_curve3_d: list[FreeEdgeCurve3D] = field(
        default_factory=list,
        metadata={
            "name": "FreeEdgeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    edge_reinforcement_ref: list[EdgeReinforcementRef] = field(
        default_factory=list,
        metadata={
            "name": "EdgeReinforcementRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffener_ref: list[StiffenerRef] = field(
        default_factory=list,
        metadata={
            "name": "StiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    panel_ref: list[PanelRef] = field(
        default_factory=list,
        metadata={
            "name": "PanelRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    seam_ref: list[SeamRef] = field(
        default_factory=list,
        metadata={
            "name": "SeamRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    surface_ref: list[SurfaceRef] = field(
        default_factory=list,
        metadata={
            "name": "SurfaceRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    edge_curve_ref: list[EdgeCurveRef] = field(
        default_factory=list,
        metadata={
            "name": "EdgeCurveRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    grid_ref: list[GridRef] = field(
        default_factory=list,
        metadata={
            "name": "GridRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class PlateCutByT:
    """
    Type definition.
    """

    class Meta:
        name = "PlateCutBy_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    hole2_dcontour: list[Hole2Dcontour] = field(
        default_factory=list,
        metadata={
            "name": "Hole2DContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    inner_contour: list[InnerContour] = field(
        default_factory=list,
        metadata={
            "name": "InnerContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    slot_contour: list[SlotContour] = field(
        default_factory=list,
        metadata={
            "name": "SlotContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SeamT(EntityBaseT):
    """
    Type definition of the Seam element describing plate seams.
    """

    class Meta:
        name = "Seam_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    trace_line: None | TraceLine = field(
        default=None,
        metadata={
            "name": "TraceLine",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SupportLimitT:
    """
    Type definition of one ordered bracket support limit, i.e. one bracket
    side.

    Introduced in 3.3.0. Refers to the connected structural object (Panel,
    Plate, Stiffener, EdgeReinforcement, Pillar or Bracket) or, for a free
    edge, to a free edge curve, with an optional lap distance.

    Attributes:
        panel_ref: The bracket is supported by a Panel.
        plate_ref: The bracket is supported by a Plate, e.g. one plate
            of a panel rather than the panel as a whole.
        stiffener_ref: The bracket is supported by a Stiffener.
        edge_reinforcement_ref: The bracket is supported by an
            EdgeReinforcement.
        pillar_ref: The bracket is supported by a Pillar.
        bracket_ref: The bracket is supported by another Bracket.
        free_edge_curve3_d: The side is a free edge, not connected to
            another object.
        lap_distance: Bracket lap distance of this side: the overlap
            width between the bracket and the connected object, measured
            in the bracket plane perpendicular to the side, from the
            bracket edge to the edge of the connected object. Absence or
            a value of 0 means the bracket is trimmed against the
            connected object.
    """

    class Meta:
        name = "SupportLimit_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    panel_ref: None | PanelRef = field(
        default=None,
        metadata={
            "name": "PanelRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    plate_ref: None | PlateRef = field(
        default=None,
        metadata={
            "name": "PlateRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffener_ref: None | StiffenerRef = field(
        default=None,
        metadata={
            "name": "StiffenerRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    edge_reinforcement_ref: None | EdgeReinforcementRef = field(
        default=None,
        metadata={
            "name": "EdgeReinforcementRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    pillar_ref: None | PillarRef = field(
        default=None,
        metadata={
            "name": "PillarRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket_ref: None | BracketRef = field(
        default=None,
        metadata={
            "name": "BracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    free_edge_curve3_d: None | FreeEdgeCurve3D = field(
        default=None,
        metadata={
            "name": "FreeEdgeCurve3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lap_distance: None | QuantityT = field(
        default=None,
        metadata={
            "name": "LapDistance",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SurfaceT(GeometryRepresentationT):
    """
    Type definition of the abstract base class for surface definitions.

    Attributes:
        face_boundary_curve: A collection of 3D curves making up a
            closed boundary. To be used whenever the surface needs to be
            bounded.
        point_on_surface: The point on the surface where the surface
            normal vector is defined.
        normal: A unit normal vector to a surface. This surface normal
            overrides the parent surface normal for NURBS and planar
            surfaces if specified.
    """

    class Meta:
        name = "Surface_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    face_boundary_curve: list[FaceBoundaryCurve] = field(
        default_factory=list,
        metadata={
            "name": "FaceBoundaryCurve",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    point_on_surface: PointOnSurface = field(
        metadata={
            "name": "PointOnSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    normal: Normal = field(
        metadata={
            "name": "Normal",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class UserDefinedBarSectionT:
    """
    Attributes:
        section_properties:
        section_outer_shape:
        section_inner_shape:
        custom_properties:
        number_of_parameters: Number of additional user-defined
            properties included in the definition.
    """

    class Meta:
        name = "UserDefinedBarSection_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    section_properties: SectionProperties = field(
        metadata={
            "name": "SectionProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    section_outer_shape: None | SectionOuterShape = field(
        default=None,
        metadata={
            "name": "SectionOuterShape",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    section_inner_shape: None | SectionInnerShape = field(
        default=None,
        metadata={
            "name": "SectionInnerShape",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    custom_properties: None | CustomProperties = field(
        default=None,
        metadata={
            "name": "CustomProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    number_of_parameters: None | int = field(
        default=None,
        metadata={
            "name": "numberOfParameters",
            "type": "Attribute",
        },
    )


@dataclass(slots=True, kw_only=True)
class CatalogueBracket(CatalogueBracketT):
    """
    One standard bracket definition holding the invariant data: parameters
    and the outer contour in 2D catalogue space (z = 0 plane).

    Catalogue frame: corner C1 (the bracket Origin) is at (0, 0, 0); side
    S1 runs along +x, which is the bracket UDirection; the bracket lies in
    the xy-plane with its normal along +z, so corners and sides are
    numbered counter-clockwise when viewed from +z. The UDirection,
    VDirection and Origin of the CatalogueBracketParameters are therefore
    (1, 0, 0), (0, 1, 0) and (0, 0, 0); the placement in the model is given
    solely by the occurrence Transformation. Catalogue brackets are planar
    and unreinforced; reinforced (e.g. flanged) or non-planar brackets are
    instantiated directly (Bracket Mode 1). Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Cone3DT(SurfaceT):
    """
    Type definition of the Cone surface defined by origin, radius and
    position of the cone tip.

    Attributes:
        origin: The origin or centre of the cone at the base.
        tip:
        base_radius:
        tip_radius: Cone tip radius (default = 0).
    """

    class Meta:
        name = "Cone3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    origin: Origin = field(
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    tip: Tip = field(
        metadata={
            "name": "Tip",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    base_radius: BaseRadius = field(
        metadata={
            "name": "BaseRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    tip_radius: None | TipRadius = field(
        default=None,
        metadata={
            "name": "TipRadius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CutBy(CutByT):
    """
    A structural concept defining a cut-out in a surface defined by a
    parametric hole or a set of generic trim curves.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Cylinder3DT(SurfaceT):
    """
    Type definition of the cylindrical surface defined by root point, axis
    direction, radius and height.

    Attributes:
        origin: Cylinder anchor position.
        axis:
        radius: Cylinder radius.
        height: Cylinder height relative to origin.
    """

    class Meta:
        name = "Cylinder3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    origin: Origin = field(
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    axis: Axis = field(
        metadata={
            "name": "Axis",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    radius: Radius = field(
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    height: Height = field(
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class EdgeReinforcement(EdgeReinforcementT):
    """
    An EdgeReinforcement is used as a faceplate or edge reinforcement for a
    Panel, Plate or Bracket.

    The EdgeReinforcement is composed of a BarSection (usually a flat bar
    profile) and is attached to a FreeEdgeCurve which is part of the Panel
    or Plate LimitedBy. The EdgeReinforcement can reference one or more
    limits for the Panel/Plate/Bracket. At the same time the
    EdgeReinforcement provides its own TraceLine to determine the actual
    extent of the reinforcement.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ExtrudedSurfaceT(SurfaceT):
    """
    Type definition of an extruded surface defined by a base curve and a
    sweep path with extent.

    Attributes:
        base_curve: The base curve which is extruded, defining an
            extruded surface when it is swept.
        sweep:
        sweep_curve:
    """

    class Meta:
        name = "ExtrudedSurface_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    base_curve: BaseCurve = field(
        metadata={
            "name": "BaseCurve",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    sweep: None | Sweep = field(
        default=None,
        metadata={
            "name": "Sweep",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    sweep_curve: None | SweepCurve = field(
        default=None,
        metadata={
            "name": "SweepCurve",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Hole2D(Hole2DT):
    """
    A 2D hole shape defined either by a parametric hole or a curve contour.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class LimitedBy(LimitedByT):
    """
    The references to limiting objects forming a closed contour of the
    parent element.

    It is not required that the set of objects is ordered in the correct
    sequence.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class NurbssurfaceT(SurfaceT):
    """
    Type definition of a Non-uniform rational basis surface definition
    defined by a grid of 3D control points.

    Attributes:
        u_nurbsproperties: Properties of the basis function in U
            direction.
        uknot_vector:
        v_nurbsproperties: Properties of the basis function in V
            direction.
        vknot_vector:
        control_pt_list:
    """

    class Meta:
        name = "NURBSSurface_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    u_nurbsproperties: UNurbsproperties = field(
        metadata={
            "name": "U_NURBSproperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    uknot_vector: UknotVector = field(
        metadata={
            "name": "UknotVector",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    v_nurbsproperties: VNurbsproperties = field(
        metadata={
            "name": "V_NURBSproperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    vknot_vector: VknotVector = field(
        metadata={
            "name": "VknotVector",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    control_pt_list: list[ControlPtList] = field(
        default_factory=list,
        metadata={
            "name": "ControlPtList",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class PlateCutBy(PlateCutByT):
    """
    A structural concept defining a cut-out in a surface defined by a
    parametric hole or a set of generic trim curves.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Seam(SeamT):
    """
    Element describing the structure concept of a plate seam.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Sphere3DT(SurfaceT):
    """
    Type definition of a Spherical surface defined by origin and radius.

    Attributes:
        origin: The origin or centre of the sphere.
        radius: The radius of the sphere.
    """

    class Meta:
        name = "Sphere3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    origin: Origin = field(
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    radius: Radius = field(
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Support1Limit(SupportLimitT):
    """
    Side S1 of the bracket, from corner C1 (the bracket Origin) to corner
    C2.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Support2Limit(SupportLimitT):
    """
    Side S2 of the bracket, from corner C2 to corner C3.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Support3Limit(SupportLimitT):
    """
    Side S3 of the bracket, from corner C3 to corner C4, or back to C1 if
    the bracket has three sides.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Support4Limit(SupportLimitT):
    """
    Side S4 of the bracket, from corner C4 to corner C5, or back to C1 if
    the bracket has four sides.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Support5Limit(SupportLimitT):
    """
    Side S5 of the bracket, from corner C5 back to corner C1.

    Introduced in 3.3.0.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Surface(SurfaceT):
    """
    Abstract base class for surface definitions.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UserDefinedBarSection(UserDefinedBarSectionT):
    """
    User defined or unknown bar type.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BarSectionT(DescriptionBaseT):
    """
    Type definition of the catalogue of rolled and welded cross-sections
    recognised by the Society.

    Attributes:
        rectangular_tube:
        octagon_bar:
        square_bar:
        bulb_flat:
        flat_bar:
        ubar:
        ibar:
        lbar_of:
        zbar:
        round_bar:
        lbar:
        tbar:
        lbar_ow:
        half_round_bar:
        hexagon_bar:
        tube:
        user_defined_bar_section:
        catalogue_reference: A reference to a standard catalogue such as
            British Steel, ANSI etc.
        type_code: Section type code from manufacturer.
        short_id: Section short id.
        manufacture:
        guidref:
    """

    class Meta:
        name = "BarSection_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    rectangular_tube: None | RectangularTube = field(
        default=None,
        metadata={
            "name": "RectangularTube",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    octagon_bar: None | OctagonBar = field(
        default=None,
        metadata={
            "name": "OctagonBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    square_bar: None | SquareBar = field(
        default=None,
        metadata={
            "name": "SquareBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulb_flat: None | BulbFlat = field(
        default=None,
        metadata={
            "name": "BulbFlat",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    flat_bar: None | FlatBar = field(
        default=None,
        metadata={
            "name": "FlatBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ubar: None | Ubar = field(
        default=None,
        metadata={
            "name": "UBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ibar: None | Ibar = field(
        default=None,
        metadata={
            "name": "IBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lbar_of: None | LbarOf = field(
        default=None,
        metadata={
            "name": "LBarOF",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    zbar: None | Zbar = field(
        default=None,
        metadata={
            "name": "ZBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    round_bar: None | RoundBar = field(
        default=None,
        metadata={
            "name": "RoundBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lbar: None | Lbar = field(
        default=None,
        metadata={
            "name": "LBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    tbar: None | Tbar = field(
        default=None,
        metadata={
            "name": "TBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    lbar_ow: None | LbarOw = field(
        default=None,
        metadata={
            "name": "LBarOW",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    half_round_bar: None | HalfRoundBar = field(
        default=None,
        metadata={
            "name": "HalfRoundBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    hexagon_bar: None | HexagonBar = field(
        default=None,
        metadata={
            "name": "HexagonBar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    tube: None | Tube = field(
        default=None,
        metadata={
            "name": "Tube",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    user_defined_bar_section: None | UserDefinedBarSection = field(
        default=None,
        metadata={
            "name": "UserDefinedBarSection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    catalogue_reference: None | str = field(
        default=None,
        metadata={
            "name": "catalogueReference",
            "type": "Attribute",
        },
    )
    type_code: None | str = field(
        default=None,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
    short_id: None | str = field(
        default=None,
        metadata={
            "name": "shortID",
            "type": "Attribute",
        },
    )
    manufacture: None | ManufactureValue = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class BracketCatalogueT(DescriptionBaseT):
    """
    Type definition of the catalogue of standard bracket definitions.
    """

    class Meta:
        name = "BracketCatalogue_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    catalogue_bracket: list[CatalogueBracket] = field(
        default_factory=list,
        metadata={
            "name": "CatalogueBracket",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class Cone3D(Cone3DT):
    """
    Definition of the Cone surface defined by origin, radius and position
    of the cone tip.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Cylinder3D(Cylinder3DT):
    """
    Definition of the cylindrical surface defined by root point, axis
    direction, radius and height.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ExtrudedSurface(ExtrudedSurfaceT):
    """
    Definition of an extruded surface defined by a base curve and either a
    sweep direction and length or a sweep curve.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HoleShapeCatalogueT(DescriptionBaseT):
    """
    Type definition of the geometry used to describe the shape of a hole.

    Attributes:
        hole2_d: 2D hole definition based on either a geometric or
            parametric definition.
    """

    class Meta:
        name = "HoleShapeCatalogue_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    hole2_d: list[Hole2D] = field(
        default_factory=list,
        metadata={
            "name": "Hole2D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class Nurbssurface(NurbssurfaceT):
    """
    Non-uniform rational basis surface definition defined by a net (grid)
    of polynomial basis functions in U and V direction.
    """

    class Meta:
        name = "NURBSSurface"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class PillarT(MemberT):
    """
    Type definition of the structural concept for pillars used as vertical
    support in ship building.

    Attributes:
        material_ref:
        section_ref:
        trace_line: The pillar trace-line represented by a Curve3D type.
        inclination:
        limited_by:
        cut_by:
        penetration:
        connection_configuration: The connection configuration at end 1
            and/or end 2 of the pillar.
        function_type:
    """

    class Meta:
        name = "Pillar_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    material_ref: MaterialRef = field(
        metadata={
            "name": "MaterialRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    section_ref: SectionRef = field(
        metadata={
            "name": "SectionRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    trace_line: TraceLine = field(
        metadata={
            "name": "TraceLine",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    inclination: list[Inclination] = field(
        default_factory=list,
        metadata={
            "name": "Inclination",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    limited_by: None | LimitedBy = field(
        default=None,
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cut_by: None | CutBy = field(
        default=None,
        metadata={
            "name": "CutBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    penetration: list[Penetration] = field(
        default_factory=list,
        metadata={
            "name": "Penetration",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    connection_configuration: list[ConnectionConfiguration] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionConfiguration",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    function_type: None | FunctionTypeValue = field(
        default=None,
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Plane3DT(SurfaceT):
    """
    Type definition of a Planar surface defined by Root Point and Normal.

    Attributes:
        udirection: Optional local U direction of the plane.
        limited_by: DEPRECATED since 3.3.0: limit surfaces with
            FaceBoundaryCurve, as for the other surfaces. Will be
            removed in 4.0.0.
    """

    class Meta:
        name = "Plane3D_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    udirection: None | Udirection = field(
        default=None,
        metadata={
            "name": "UDirection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    limited_by: None | LimitedBy = field(
        default=None,
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Sphere3D(Sphere3DT):
    """
    Definition of a Spherical surface defined by origin and radius.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SplitByT:
    """
    Type definition of Structural concepts defining the subdivision of a
    panel into plates split by one or more seams.
    """

    class Meta:
        name = "SplitBy_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    seam: list[Seam] = field(
        default_factory=list,
        metadata={
            "name": "Seam",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class StiffenerT(StructurePartT):
    """
    Type definition of the Stiffener structure concept.

    Attributes:
        trace_line:
        material_ref:
        section_ref:
        inclination:
        end_cut_end1: The stiffener end cut detailing at end 1.
        end_cut_end2: The stiffener end cut detailing at end 2.
        offset:
        connection_configuration: The stiffener end configuration at end
            1 and/or end 2 of the parent stiffener.
        penetration: A structural concept of stiffener penetration
            configurations typically used in shipbuilding.
        cut_by:
        limited_by: The references to limiting objects forming a closed
            contour of the parent element.
        function_type:
        orientation_rule: The orientation rule for the stiffener. The
            rule will help to orientate the stiffener. The stiffener
            Inclination determines the orientation of the flange and the
            web side.
    """

    class Meta:
        name = "Stiffener_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    trace_line: TraceLine = field(
        metadata={
            "name": "TraceLine",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    material_ref: MaterialRef = field(
        metadata={
            "name": "MaterialRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    section_ref: SectionRef = field(
        metadata={
            "name": "SectionRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    inclination: list[Inclination] = field(
        default_factory=list,
        metadata={
            "name": "Inclination",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    end_cut_end1: None | EndCutEnd1 = field(
        default=None,
        metadata={
            "name": "EndCutEnd1",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    end_cut_end2: None | EndCutEnd2 = field(
        default=None,
        metadata={
            "name": "EndCutEnd2",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    offset: None | Offset = field(
        default=None,
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    connection_configuration: list[ConnectionConfiguration] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionConfiguration",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    penetration: list[Penetration] = field(
        default_factory=list,
        metadata={
            "name": "Penetration",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cut_by: None | CutBy = field(
        default=None,
        metadata={
            "name": "CutBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    limited_by: None | LimitedBy = field(
        default=None,
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    function_type: None | FunctionTypeValue = field(
        default=None,
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    orientation_rule: None | OrientationRuleValue = field(
        default=None,
        metadata={
            "name": "orientationRule",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class BarSection(BarSectionT):
    """
    A catalogue of rolled and welded cross-sections recognised by the
    Society.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BracketCatalogue(BracketCatalogueT):
    """
    Catalogue of standard bracket definitions.

    Introduced in 3.3.0: bracket occurrences reference catalogue entries
    via CatalogueBracketRef and a Transformation from the 2D catalogue
    space to 3D model space.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class HoleShapeCatalogue(HoleShapeCatalogueT):
    """
    Catalogue of 2D hole shapes.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Pillar(PillarT):
    """
    Structural concept for pillars used as vertical support in ship
    building.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Plane3D(Plane3DT):
    """
    Definition of a Planar surface defined by Root Point and Normal.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SplitBy(SplitByT):
    """
    Structural concepts defining the subdivision of a panel into plates
    split by one or more seams.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Stiffener(StiffenerT):
    """
    Element describing the structure concept of type stiffeners which are
    attached to plating and constitute the scantlings.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class StiffenedByT:
    """
    Type definition of the structural concept defining the stiffeners which
    belong to a panel as a choice of a Stiffener or EdgeReinforcement.
    """

    class Meta:
        name = "StiffenedBy_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    stiffener: list[Stiffener] = field(
        default_factory=list,
        metadata={
            "name": "Stiffener",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    edge_reinforcement: list[EdgeReinforcement] = field(
        default_factory=list,
        metadata={
            "name": "EdgeReinforcement",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class SurfaceCollectionT(DescriptionBaseT):
    class Meta:
        name = "SurfaceCollection_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    plane3_d: list[Plane3D] = field(
        default_factory=list,
        metadata={
            "name": "Plane3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbssurface: list[Nurbssurface] = field(
        default_factory=list,
        metadata={
            "name": "NURBSSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    extruded_surface: list[ExtrudedSurface] = field(
        default_factory=list,
        metadata={
            "name": "ExtrudedSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    sphere3_d: list[Sphere3D] = field(
        default_factory=list,
        metadata={
            "name": "Sphere3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cone3_d: list[Cone3D] = field(
        default_factory=list,
        metadata={
            "name": "Cone3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cylinder3_d: list[Cylinder3D] = field(
        default_factory=list,
        metadata={
            "name": "Cylinder3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    guidref: None | str = field(
        default=None,
        metadata={
            "name": "GUIDRef",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "pattern": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
        },
    )


@dataclass(slots=True, kw_only=True)
class UnboundedGeometryT:
    """
    Type definition of an unbounded surface geometry of the parent element.
    """

    class Meta:
        name = "UnboundedGeometry_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    plane3_d: list[Plane3D] = field(
        default_factory=list,
        metadata={
            "name": "Plane3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbssurface: list[Nurbssurface] = field(
        default_factory=list,
        metadata={
            "name": "NURBSSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    extruded_surface: list[ExtrudedSurface] = field(
        default_factory=list,
        metadata={
            "name": "ExtrudedSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    sphere3_d: list[Sphere3D] = field(
        default_factory=list,
        metadata={
            "name": "Sphere3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cone3_d: list[Cone3D] = field(
        default_factory=list,
        metadata={
            "name": "Cone3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cylinder3_d: list[Cylinder3D] = field(
        default_factory=list,
        metadata={
            "name": "Cylinder3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    unbounded_grid_ref: list[UnboundedGridRef] = field(
        default_factory=list,
        metadata={
            "name": "UnboundedGridRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    unbounded_surface_ref: list[UnboundedSurfaceRef] = field(
        default_factory=list,
        metadata={
            "name": "UnboundedSurfaceRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class XsectionCatalogueT(NamedEntityT):
    """
    Type definition of the cross-section types for stiffeners and their
    properties recognised by the Society.
    """

    class Meta:
        name = "XSectionCatalogue_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    bar_section: list[BarSection] = field(
        default_factory=list,
        metadata={
            "name": "BarSection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )


@dataclass(slots=True, kw_only=True)
class StiffenedBy(StiffenedByT):
    """
    Structural concept defining the stiffeners which belong to a panel.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class SurfaceCollection(SurfaceCollectionT):
    """
    A collection of any number of surfaces.

    The surfaces have to be connected (no disjoint surfaces). Most
    typically the SurfaceCollection will include the outer shell geometry
    definition of the vessel.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class UnboundedGeometry(UnboundedGeometryT):
    """
    The unbounded surface geometry of the parent element.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class XsectionCatalogue(XsectionCatalogueT):
    """
    The cross-section types for stiffeners and their properties recognised
    by the Society.
    """

    class Meta:
        name = "XSectionCatalogue"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class BracketT(StructurePartT):
    """
    Type definition of Structural concept of brackets used in shipbuilding.

    Attributes:
        bracket_parameters:
        plate_material:
        offset:
        outer_contour:
        unbounded_geometry:
        limited_by: DEPRECATED since 3.3.0 for Bracket: superseded by
            the ordered SupportNLimit elements. Retained for backward
            compatibility.
        support1_limit:
        support2_limit:
        support3_limit:
        support4_limit:
        support5_limit:
        cut_by:
        inner_contour:
        stiffened_by:
        catalogue_bracket_ref:
        transformation:
        function_type:
    """

    class Meta:
        name = "Bracket_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    bracket_parameters: None | BracketParameters = field(
        default=None,
        metadata={
            "name": "BracketParameters",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    plate_material: list[PlateMaterial] = field(
        default_factory=list,
        metadata={
            "name": "PlateMaterial",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    offset: list[Offset] = field(
        default_factory=list,
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    outer_contour: list[OuterContour] = field(
        default_factory=list,
        metadata={
            "name": "OuterContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    unbounded_geometry: None | UnboundedGeometry = field(
        default=None,
        metadata={
            "name": "UnboundedGeometry",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    limited_by: None | LimitedBy = field(
        default=None,
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    support1_limit: list[Support1Limit] = field(
        default_factory=list,
        metadata={
            "name": "Support1Limit",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    support2_limit: list[Support2Limit] = field(
        default_factory=list,
        metadata={
            "name": "Support2Limit",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    support3_limit: list[Support3Limit] = field(
        default_factory=list,
        metadata={
            "name": "Support3Limit",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    support4_limit: list[Support4Limit] = field(
        default_factory=list,
        metadata={
            "name": "Support4Limit",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    support5_limit: list[Support5Limit] = field(
        default_factory=list,
        metadata={
            "name": "Support5Limit",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    cut_by: list[CutBy] = field(
        default_factory=list,
        metadata={
            "name": "CutBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    inner_contour: list[InnerContour] = field(
        default_factory=list,
        metadata={
            "name": "InnerContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffened_by: list[StiffenedBy] = field(
        default_factory=list,
        metadata={
            "name": "StiffenedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "max_occurs": 2,
        },
    )
    catalogue_bracket_ref: None | CatalogueBracketRef = field(
        default=None,
        metadata={
            "name": "CatalogueBracketRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    transformation: None | Transformation = field(
        default=None,
        metadata={
            "name": "Transformation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    function_type: None | FunctionTypeValue = field(
        default=None,
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ClassCatalogueT(DescriptionBaseT):
    """
    Type definition of the Class catalogues provided as part of the OCX.

    Attributes:
        material_catalogue: Catalogue of material types and their
            properties.
        xsection_catalogue: Catalogue of section types and their
            properties.
        hole_shape_catalogue: Catalogue of 2D hole shapes.
        bracket_catalogue: Catalogue of standard bracket definitions.
            Introduced in 3.3.0.
    """

    class Meta:
        name = "ClassCatalogue_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    material_catalogue: MaterialCatalogue = field(
        metadata={
            "name": "MaterialCatalogue",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    xsection_catalogue: None | XsectionCatalogue = field(
        default=None,
        metadata={
            "name": "XSectionCatalogue",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    hole_shape_catalogue: None | HoleShapeCatalogue = field(
        default=None,
        metadata={
            "name": "HoleShapeCatalogue",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket_catalogue: None | BracketCatalogue = field(
        default=None,
        metadata={
            "name": "BracketCatalogue",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class CompartmentFaceT(EntityBaseT):
    """
    Type definition of the face of a compartment defined by a surface
    boundary.

    Attributes:
        unbounded_geometry:
        face_boundary_curve: A collection of 3D curves making up the
            closed boundary of the compartment face.
    """

    class Meta:
        name = "CompartmentFace_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    unbounded_geometry: UnboundedGeometry = field(
        metadata={
            "name": "UnboundedGeometry",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    face_boundary_curve: FaceBoundaryCurve = field(
        metadata={
            "name": "FaceBoundaryCurve",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class PlateT(StructurePartT):
    """
    Type definition of Structural concept of plates used in shipbuilding.

    Attributes:
        net_area:
        outer_contour:
        plate_material:
        limited_by:
        offset: The material offset from the parent surface. A material
            offset is measured positive along the parent surface normal
            vector.
        unbounded_geometry:
        plate_cut_by: A structural concept defining a cut-out in a
            surface defined by a parametric hole or a set of generic
            trim curves. Cut-outs on plate will only remove material of
            the parent plate, no other parts. A given cut-out shall be
            defined either on the Panel or on the Plate, not on both.
        point_on_surface:
        function_type:
    """

    class Meta:
        name = "Plate_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    net_area: NetArea = field(
        metadata={
            "name": "NetArea",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    outer_contour: list[OuterContour] = field(
        default_factory=list,
        metadata={
            "name": "OuterContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    plate_material: PlateMaterial = field(
        metadata={
            "name": "PlateMaterial",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    limited_by: None | LimitedBy = field(
        default=None,
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    offset: None | Offset = field(
        default=None,
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    unbounded_geometry: None | UnboundedGeometry = field(
        default=None,
        metadata={
            "name": "UnboundedGeometry",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    plate_cut_by: None | PlateCutBy = field(
        default=None,
        metadata={
            "name": "PlateCutBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    point_on_surface: None | PointOnSurface = field(
        default=None,
        metadata={
            "name": "PointOnSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    function_type: None | FunctionTypeValue = field(
        default=None,
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ReferenceSurfacesT:
    """
    Type definition of a collection of surfaces.
    """

    class Meta:
        name = "ReferenceSurfaces_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    plane3_d: list[Plane3D] = field(
        default_factory=list,
        metadata={
            "name": "Plane3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    nurbssurface: list[Nurbssurface] = field(
        default_factory=list,
        metadata={
            "name": "NURBSSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    extruded_surface: list[ExtrudedSurface] = field(
        default_factory=list,
        metadata={
            "name": "ExtrudedSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    sphere3_d: list[Sphere3D] = field(
        default_factory=list,
        metadata={
            "name": "Sphere3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cone3_d: list[Cone3D] = field(
        default_factory=list,
        metadata={
            "name": "Cone3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cylinder3_d: list[Cylinder3D] = field(
        default_factory=list,
        metadata={
            "name": "Cylinder3D",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    surface_collection: list[SurfaceCollection] = field(
        default_factory=list,
        metadata={
            "name": "SurfaceCollection",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Bracket(BracketT):
    """
    Structural concept of brackets used in shipbuilding.

    The bracket MassProperties (weight and centre of gravity) include any
    bracket stiffeners (StiffenedBy) and the flange or edge reinforcement,
    if present.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ClassCatalogue(ClassCatalogueT):
    """
    The Class catalogues provided as part of the OCX.

    The catalogue can hold the society’s definitions of cross-sections,
    materials, hole shapes etc.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CompartmentFace(CompartmentFaceT):
    """
    The face of a compartment defined by a surface boundary.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Plate(PlateT):
    """
    Structural concept of plates used in shipbuilding.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ReferenceSurfaces(ReferenceSurfacesT):
    """
    Collection of frequently used surfaces which are referenced by more
    than one object.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class CompartmentT(EntityBaseT):
    """
    Type definition of the concept of a compartment part of the vessel
    capacity plan representing a closed volume (space) defined by enclosing
    structure panels.

    Attributes:
        compartment_properties:
        compartment_face: The face of a compartment defined by a surface
            boundary. All faces must make up a CLOSED volume defining
            the compartment.
        external_geometry_ref:
        bulk_cargo:
        liquid_cargo:
        unit_cargo:
        compartment_purpose:
        user_defined_purpose:
    """

    class Meta:
        name = "Compartment_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    compartment_properties: CompartmentProperties = field(
        metadata={
            "name": "CompartmentProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    compartment_face: list[CompartmentFace] = field(
        default_factory=list,
        metadata={
            "name": "CompartmentFace",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    external_geometry_ref: None | ExternalGeometryRef = field(
        default=None,
        metadata={
            "name": "ExternalGeometryRef",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bulk_cargo: None | BulkCargo = field(
        default=None,
        metadata={
            "name": "BulkCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    liquid_cargo: None | LiquidCargo = field(
        default=None,
        metadata={
            "name": "LiquidCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    unit_cargo: None | UnitCargo = field(
        default=None,
        metadata={
            "name": "UnitCargo",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    compartment_purpose: CompartmentPurposeValue = field(
        metadata={
            "name": "compartmentPurpose",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    user_defined_purpose: None | str = field(
        default=None,
        metadata={
            "name": "userDefinedPurpose",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class ComposedOfT:
    class Meta:
        name = "ComposedOf_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    plate: list[Plate] = field(
        default_factory=list,
        metadata={
            "name": "Plate",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    bracket: list[Bracket] = field(
        default_factory=list,
        metadata={
            "name": "Bracket",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    pillar: list[Pillar] = field(
        default_factory=list,
        metadata={
            "name": "Pillar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Compartment(CompartmentT):
    """
    The concept of a compartment part of the vessel capacity plan
    representing a closed volume (space) defined by enclosing surface
    geometry.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ComposedOf(ComposedOfT):
    """
    Element representing the structural concepts which composes a structure
    Panel.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class ArrangementT(DescriptionBaseT):
    """
    Type definition of the vessel arrangement (of compartments).

    Attributes:
        compartment: The concept of a compartment part of the vessel
            arrangement representing a CLOSED volume (space) defined by
            enclosing surface geometry.
        physical_space:
    """

    class Meta:
        name = "Arrangement_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    compartment: list[Compartment] = field(
        default_factory=list,
        metadata={
            "name": "Compartment",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    physical_space: list[PhysicalSpace] = field(
        default_factory=list,
        metadata={
            "name": "PhysicalSpace",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class PanelT(EntityBaseT):
    """
    Type definition of Structural concept of shipbuilding panels.

    Panels can typically be composed of plates, seams and stiffeners.

    Attributes:
        unbounded_geometry: The unbounded surface geometry of the parent
            element. Can be a patch of connected surfaces.
        limited_by:
        composed_of: The element representing the structural concepts
            which composes the structural Panel. If no ComposedOf
            definition is given, the Panel is treated as a virtual
            panel. A virtual panel is used to limit other objects
            defining the model topology.
        mass_properties:
        outer_contour:
        point_on_surface: For multiple surface solutions, a point on the
            resulting surface must be provided.
        stiffened_by:
        split_by:
        cut_by: A structural concept defining a cut-out in a surface
            defined by a parametric hole or a set of generic trim
            curves. Cut-out on panels will cut material on all the panel
            plates touched by the cut-out shape. A given cut-out shall
            be defined either on the Panel or on the Plate, not on both.
        function_type:
        tightness:
    """

    class Meta:
        name = "Panel_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    unbounded_geometry: UnboundedGeometry = field(
        metadata={
            "name": "UnboundedGeometry",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    limited_by: LimitedBy = field(
        metadata={
            "name": "LimitedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    composed_of: ComposedOf = field(
        metadata={
            "name": "ComposedOf",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    mass_properties: None | MassProperties = field(
        default=None,
        metadata={
            "name": "MassProperties",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    outer_contour: list[OuterContour] = field(
        default_factory=list,
        metadata={
            "name": "OuterContour",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    point_on_surface: None | PointOnSurface = field(
        default=None,
        metadata={
            "name": "PointOnSurface",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffened_by: None | StiffenedBy = field(
        default=None,
        metadata={
            "name": "StiffenedBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    split_by: None | SplitBy = field(
        default=None,
        metadata={
            "name": "SplitBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    cut_by: None | CutBy = field(
        default=None,
        metadata={
            "name": "CutBy",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    function_type: FunctionTypeValue = field(
        metadata={
            "name": "functionType",
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    tightness: TightnessValue = field(
        metadata={
            "type": "Attribute",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )


@dataclass(slots=True, kw_only=True)
class Arrangement(ArrangementT):
    """
    The vessel arrangement or capacity plan defined by its compartments.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class Panel(PanelT):
    """
    Structural concept of shipbuilding panels.

    Panels can typically be composed of plates, seams and stiffeners.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class VesselT(FormT):
    """
    Type definition of the Vessel asset subject to Classification.

    Attributes:
        coordinate_system: The vessel coordinate system definition. If
            not present, it is assumed that the Vessel is modelled in
            the global coordinate frame.
        classification_data:
        builder_information:
        tonnage_data:
        statutory_data:
        ship_designation:
        design_view:
        arrangement:
        reference_surfaces: Collection of frequently used surfaces which
            are referenced by more than one object. Will typically
            contain the outer shell definition.
        panel:
        plate:
        stiffener:
        bracket:
        pillar:
    """

    class Meta:
        name = "Vessel_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    coordinate_system: list[CoordinateSystem] = field(
        default_factory=list,
        metadata={
            "name": "CoordinateSystem",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
            "min_occurs": 1,
        },
    )
    classification_data: ClassificationData = field(
        metadata={
            "name": "ClassificationData",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    builder_information: None | BuilderInformation = field(
        default=None,
        metadata={
            "name": "BuilderInformation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    tonnage_data: None | TonnageData = field(
        default=None,
        metadata={
            "name": "TonnageData",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    statutory_data: None | StatutoryData = field(
        default=None,
        metadata={
            "name": "StatutoryData",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    ship_designation: None | ShipDesignation = field(
        default=None,
        metadata={
            "name": "ShipDesignation",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    design_view: list[DesignView] = field(
        default_factory=list,
        metadata={
            "name": "DesignView",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    arrangement: None | Arrangement = field(
        default=None,
        metadata={
            "name": "Arrangement",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    reference_surfaces: None | ReferenceSurfaces = field(
        default=None,
        metadata={
            "name": "ReferenceSurfaces",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    panel: list[Panel] = field(
        default_factory=list,
        metadata={
            "name": "Panel",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    plate: list[Plate] = field(
        default_factory=list,
        metadata={
            "name": "Plate",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    stiffener: list[Stiffener] = field(
        default_factory=list,
        metadata={
            "name": "Stiffener",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    bracket: list[Bracket] = field(
        default_factory=list,
        metadata={
            "name": "Bracket",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    pillar: list[Pillar] = field(
        default_factory=list,
        metadata={
            "name": "Pillar",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class Vessel(VesselT):
    """
    Vessel asset subject to Classification.
    """

    class Meta:
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )


@dataclass(slots=True, kw_only=True)
class OcxXmlT(DocumentBaseT):
    """
    Root type of the schema.

    Attributes:
        vessel:
        class_catalogue: The Class catalogues provided as part of the
            OCX. The catalogue can hold the society's definitions of
            cross-sections, materials, hole shapes etc.
        units_ml:
        equipments:
    """

    class Meta:
        name = "ocxXML_T"
        target_namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )

    vessel: None | Vessel = field(
        default=None,
        metadata={
            "name": "Vessel",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )
    class_catalogue: ClassCatalogue = field(
        metadata={
            "name": "ClassCatalogue",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        }
    )
    units_ml: UnitsMl = field(
        metadata={
            "name": "UnitsML",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:unitsml:schema:xsd:UnitsMLSchema_lite-0.9.18",
        }
    )
    equipments: None | Equipments = field(
        default=None,
        metadata={
            "name": "Equipments",
            "type": "Element",
            "namespace": "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd",
        },
    )


@dataclass(slots=True, kw_only=True)
class OcxXml(OcxXmlT):
    """
    Root element of the schema.
    """

    class Meta:
        name = "ocxXML"
        namespace = (
            "https://3docx.org/fileadmin//ocx_schema//V330rc1//OCX_Schema.xsd"
        )
