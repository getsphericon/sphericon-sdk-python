from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .compared_path import ComparedPath

@dataclass
class WorkspaceResultComparison(AdditionalDataHolder, BackedModel, Parsable):
    """
    A path of a Split against the first on one Result. It has no status and no direction: no Resultis called significant, since among many comparisons some differ by chance (ADR 0404)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The first path of the Split
    control: Optional[ComparedPath] = None
    # The path's share minus the control's
    difference: Optional[float] = None
    # The lower bound of the true difference, at the level the Split's other figures share (a Resultis not one of the comparisons that level is divided over; with no other figure it is dividedover the paths compared with the first); absent while the interval has no width to give
    lower: Optional[float] = None
    # The path compared with it
    path: Optional[ComparedPath] = None
    # The upper bound of the true difference, absent as `lower` is
    upper: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkspaceResultComparison:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkspaceResultComparison
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WorkspaceResultComparison()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .compared_path import ComparedPath

        from .compared_path import ComparedPath

        fields: dict[str, Callable[[Any], None]] = {
            "control": lambda n : setattr(self, 'control', n.get_object_value(ComparedPath)),
            "difference": lambda n : setattr(self, 'difference', n.get_float_value()),
            "lower": lambda n : setattr(self, 'lower', n.get_float_value()),
            "path": lambda n : setattr(self, 'path', n.get_object_value(ComparedPath)),
            "upper": lambda n : setattr(self, 'upper', n.get_float_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value("control", self.control)
        writer.write_float_value("difference", self.difference)
        writer.write_float_value("lower", self.lower)
        writer.write_object_value("path", self.path)
        writer.write_float_value("upper", self.upper)
        writer.write_additional_data_value(self.additional_data)
    

