from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_whats_app_broadcast_variant_input_channel import UpdateWhatsAppBroadcastVariantInput_channel
    from .whats_app_content import WhatsAppContent

@dataclass
class UpdateWhatsAppBroadcastVariantInput(BackedModel, Parsable):
    """
    The Variant of a WhatsApp Broadcast as an update writes it
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The Channel the content is for: the Broadcast's own
    channel: Optional[UpdateWhatsAppBroadcastVariantInput_channel] = None
    # The template and the values it takes, written whole
    content: Optional[WhatsAppContent] = None
    # The id of the Variant to write; omitted is the Variant at its place in the list when no Variant names an id, else a new one
    id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateWhatsAppBroadcastVariantInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateWhatsAppBroadcastVariantInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateWhatsAppBroadcastVariantInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_whats_app_broadcast_variant_input_channel import UpdateWhatsAppBroadcastVariantInput_channel
        from .whats_app_content import WhatsAppContent

        from .update_whats_app_broadcast_variant_input_channel import UpdateWhatsAppBroadcastVariantInput_channel
        from .whats_app_content import WhatsAppContent

        fields: dict[str, Callable[[Any], None]] = {
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(UpdateWhatsAppBroadcastVariantInput_channel)),
            "content": lambda n : setattr(self, 'content', n.get_object_value(WhatsAppContent)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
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
        writer.write_enum_value("channel", self.channel)
        writer.write_object_value("content", self.content)
        writer.write_str_value("id", self.id)
    

