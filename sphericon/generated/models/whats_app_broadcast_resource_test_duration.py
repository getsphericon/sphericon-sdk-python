from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .whats_app_broadcast_resource_test_duration_member1 import WhatsAppBroadcastResource_testDurationMember1

@dataclass
class WhatsAppBroadcastResource_testDuration(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes int, WhatsAppBroadcastResource_testDurationMember1
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type int
    integer: Optional[int] = None
    # Composed type representation for type WhatsAppBroadcastResource_testDurationMember1
    whats_app_broadcast_resource_test_duration_member1: Optional[WhatsAppBroadcastResource_testDurationMember1] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppBroadcastResource_testDuration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppBroadcastResource_testDuration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = WhatsAppBroadcastResource_testDuration()
        if integer_value := parse_node.get_int_value():
            result.integer = integer_value
        else:
            from .whats_app_broadcast_resource_test_duration_member1 import WhatsAppBroadcastResource_testDurationMember1

            result.whats_app_broadcast_resource_test_duration_member1 = WhatsAppBroadcastResource_testDurationMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .whats_app_broadcast_resource_test_duration_member1 import WhatsAppBroadcastResource_testDurationMember1

        if self.whats_app_broadcast_resource_test_duration_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.whats_app_broadcast_resource_test_duration_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.integer:
            writer.write_int_value(None, self.integer)
        else:
            writer.write_object_value(None, self.whats_app_broadcast_resource_test_duration_member1)
    

