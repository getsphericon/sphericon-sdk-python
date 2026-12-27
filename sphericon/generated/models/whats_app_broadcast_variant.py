from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .stored_whats_app_content import StoredWhatsAppContent
    from .whats_app_broadcast_variant_channel import WhatsAppBroadcastVariant_channel

@dataclass
class WhatsAppBroadcastVariant(AdditionalDataHolder, BackedModel, Parsable):
    """
    A Variant of a WhatsApp Broadcast as stored
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The Channel the content is for
    channel: Optional[WhatsAppBroadcastVariant_channel] = None
    # The template and the values it takes; null while none is chosen
    content: Optional[StoredWhatsAppContent] = None
    # The Variant's id, which an update may send back
    id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppBroadcastVariant:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppBroadcastVariant
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppBroadcastVariant()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .stored_whats_app_content import StoredWhatsAppContent
        from .whats_app_broadcast_variant_channel import WhatsAppBroadcastVariant_channel

        from .stored_whats_app_content import StoredWhatsAppContent
        from .whats_app_broadcast_variant_channel import WhatsAppBroadcastVariant_channel

        fields: dict[str, Callable[[Any], None]] = {
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(WhatsAppBroadcastVariant_channel)),
            "content": lambda n : setattr(self, 'content', n.get_object_value(StoredWhatsAppContent)),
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
        writer.write_additional_data_value(self.additional_data)
    

