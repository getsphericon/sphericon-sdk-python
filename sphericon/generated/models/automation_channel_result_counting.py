from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_channel_result_counting_member1 import AutomationChannelResult_countingMember1

@dataclass
class AutomationChannelResult_counting(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes AutomationChannelResult_countingMember1, float
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type AutomationChannelResult_countingMember1
    automation_channel_result_counting_member1: Optional[AutomationChannelResult_countingMember1] = None
    # Composed type representation for type float
    float: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationChannelResult_counting:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationChannelResult_counting
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = AutomationChannelResult_counting()
        if float_value := parse_node.get_float_value():
            result.float = float_value
        else:
            from .automation_channel_result_counting_member1 import AutomationChannelResult_countingMember1

            result.automation_channel_result_counting_member1 = AutomationChannelResult_countingMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_channel_result_counting_member1 import AutomationChannelResult_countingMember1

        if self.automation_channel_result_counting_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.automation_channel_result_counting_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.float:
            writer.write_float_value(None, self.float)
        else:
            writer.write_object_value(None, self.automation_channel_result_counting_member1)
    

