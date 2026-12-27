from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_channel_result import AutomationChannelResult
    from .automation_workspace_result_counting import AutomationWorkspaceResult_counting

@dataclass
class AutomationWorkspaceResult(AdditionalDataHolder, BackedModel, Parsable):
    """
    One Result of the Workspace's list over the Automation's whole history (ADR 0404)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Those of `count` that happened after the Enrollment that sent the clicked message ended
    after_end: Optional[int] = None
    # The same figure for each Channel that has sent
    channels: Optional[list[AutomationChannelResult]] = None
    # Credited Events
    count: Optional[int] = None
    # Share of the past credited, while partial
    counting: Optional[AutomationWorkspaceResult_counting] = None
    # Surrounding spaces are trimmed; a name empty then is refused (400)
    name: Optional[str] = None
    # Share of tracked messages with one (0-1)
    rate: Optional[float] = None
    # An id: a decimal string
    result_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationWorkspaceResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationWorkspaceResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationWorkspaceResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_channel_result import AutomationChannelResult
        from .automation_workspace_result_counting import AutomationWorkspaceResult_counting

        from .automation_channel_result import AutomationChannelResult
        from .automation_workspace_result_counting import AutomationWorkspaceResult_counting

        fields: dict[str, Callable[[Any], None]] = {
            "afterEnd": lambda n : setattr(self, 'after_end', n.get_int_value()),
            "channels": lambda n : setattr(self, 'channels', n.get_collection_of_object_values(AutomationChannelResult)),
            "count": lambda n : setattr(self, 'count', n.get_int_value()),
            "counting": lambda n : setattr(self, 'counting', n.get_object_value(AutomationWorkspaceResult_counting)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "rate": lambda n : setattr(self, 'rate', n.get_float_value()),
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
        writer.write_int_value("afterEnd", self.after_end)
        writer.write_collection_of_object_values("channels", self.channels)
        writer.write_int_value("count", self.count)
        writer.write_object_value("counting", self.counting)
        writer.write_str_value("name", self.name)
        writer.write_float_value("rate", self.rate)
        writer.write_str_value("resultId", self.result_id)
        writer.write_additional_data_value(self.additional_data)
    

