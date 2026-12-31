from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .email_broadcast_resource_test_duration_member1 import EmailBroadcastResource_testDurationMember1

@dataclass
class EmailBroadcastResource_testDuration(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes EmailBroadcastResource_testDurationMember1, int
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type EmailBroadcastResource_testDurationMember1
    email_broadcast_resource_test_duration_member1: Optional[EmailBroadcastResource_testDurationMember1] = None
    # Composed type representation for type int
    integer: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EmailBroadcastResource_testDuration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EmailBroadcastResource_testDuration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = EmailBroadcastResource_testDuration()
        if integer_value := parse_node.get_int_value():
            result.integer = integer_value
        else:
            from .email_broadcast_resource_test_duration_member1 import EmailBroadcastResource_testDurationMember1

            result.email_broadcast_resource_test_duration_member1 = EmailBroadcastResource_testDurationMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .email_broadcast_resource_test_duration_member1 import EmailBroadcastResource_testDurationMember1

        if self.email_broadcast_resource_test_duration_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.email_broadcast_resource_test_duration_member1)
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
            writer.write_object_value(None, self.email_broadcast_resource_test_duration_member1)
    

