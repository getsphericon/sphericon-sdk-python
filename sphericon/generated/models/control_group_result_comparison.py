from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .control_group_comparison import ControlGroupComparison

@dataclass
class ControlGroupResultComparison(AdditionalDataHolder, BackedModel, Parsable):
    """
    One Result of the Workspace's Results list in a Control group period (ADR 0404)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The share of the Contacts of each side, 0 to 1, with at least one Event of the Result from thestart of the period to its end, by the Event's own time: a Contact counts once, however many ithad. The Events counted are those of the Summary that have a Contact: loaded history and Eventsa later Identify linked are in, an order Event sent by the tracker is not. Read from the Eventswhen the report is, so a new Result has its figures for every period at once.
    contact_share: Optional[ControlGroupComparison] = None
    # Surrounding spaces are trimmed; a name empty then is refused (400)
    name: Optional[str] = None
    # An id: a decimal string
    result_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ControlGroupResultComparison:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ControlGroupResultComparison
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ControlGroupResultComparison()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .control_group_comparison import ControlGroupComparison

        from .control_group_comparison import ControlGroupComparison

        fields: dict[str, Callable[[Any], None]] = {
            "contactShare": lambda n : setattr(self, 'contact_share', n.get_object_value(ControlGroupComparison)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "resultId": lambda n : setattr(self, 'result_id', n.get_str_value()),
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
        writer.write_object_value("contactShare", self.contact_share)
        writer.write_str_value("name", self.name)
        writer.write_str_value("resultId", self.result_id)
        writer.write_additional_data_value(self.additional_data)
    

