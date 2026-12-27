from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .workspace_result_figure_counting import WorkspaceResultFigure_counting

@dataclass
class WorkspaceResultFigure(AdditionalDataHolder, BackedModel, Parsable):
    """
    A report's figure of one Result over its messages (ADR 0404)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Credited Events
    count: Optional[int] = None
    # Share of the past credited, while partial
    counting: Optional[WorkspaceResultFigure_counting] = None
    # Share of tracked messages with one (0-1)
    rate: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkspaceResultFigure:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkspaceResultFigure
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WorkspaceResultFigure()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .workspace_result_figure_counting import WorkspaceResultFigure_counting

        from .workspace_result_figure_counting import WorkspaceResultFigure_counting

        fields: dict[str, Callable[[Any], None]] = {
            "count": lambda n : setattr(self, 'count', n.get_int_value()),
            "counting": lambda n : setattr(self, 'counting', n.get_object_value(WorkspaceResultFigure_counting)),
            "rate": lambda n : setattr(self, 'rate', n.get_float_value()),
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
        writer.write_int_value("count", self.count)
        writer.write_object_value("counting", self.counting)
        writer.write_float_value("rate", self.rate)
        writer.write_additional_data_value(self.additional_data)
    

