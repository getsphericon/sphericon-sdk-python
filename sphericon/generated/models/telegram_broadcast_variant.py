from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .telegram_broadcast_variant_channel import TelegramBroadcastVariant_channel
    from .telegram_broadcast_variant_image_url import TelegramBroadcastVariant_imageUrl
    from .telegram_broadcast_variant_unsubscribe_button import TelegramBroadcastVariant_unsubscribeButton
    from .telegram_button import TelegramButton

@dataclass
class TelegramBroadcastVariant(AdditionalDataHolder, BackedModel, Parsable):
    """
    A Variant of a Telegram Broadcast as stored: Telegram's content (ADR 0152)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The link buttons under the message, one per row, in order
    buttons: Optional[list[TelegramButton]] = None
    # The Channel the content is for
    channel: Optional[TelegramBroadcastVariant_channel] = None
    # The Variant's id, which an update may send back
    id: Optional[str] = None
    # The https image sent with the message, its caption being the text; null for a text message
    image_url: Optional[TelegramBroadcastVariant_imageUrl] = None
    # Whether a link in the text unfolds a preview
    link_preview: Optional[bool] = None
    # The message text in Telegram's HTML subset, with Liquid merge tags
    text: Optional[str] = None
    # The label of the unsubscribe button under the message; null for none
    unsubscribe_button: Optional[TelegramBroadcastVariant_unsubscribeButton] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TelegramBroadcastVariant:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TelegramBroadcastVariant
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TelegramBroadcastVariant()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .telegram_broadcast_variant_channel import TelegramBroadcastVariant_channel
        from .telegram_broadcast_variant_image_url import TelegramBroadcastVariant_imageUrl
        from .telegram_broadcast_variant_unsubscribe_button import TelegramBroadcastVariant_unsubscribeButton
        from .telegram_button import TelegramButton

        from .telegram_broadcast_variant_channel import TelegramBroadcastVariant_channel
        from .telegram_broadcast_variant_image_url import TelegramBroadcastVariant_imageUrl
        from .telegram_broadcast_variant_unsubscribe_button import TelegramBroadcastVariant_unsubscribeButton
        from .telegram_button import TelegramButton

        fields: dict[str, Callable[[Any], None]] = {
            "buttons": lambda n : setattr(self, 'buttons', n.get_collection_of_object_values(TelegramButton)),
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(TelegramBroadcastVariant_channel)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "imageUrl": lambda n : setattr(self, 'image_url', n.get_object_value(TelegramBroadcastVariant_imageUrl)),
            "linkPreview": lambda n : setattr(self, 'link_preview', n.get_bool_value()),
            "text": lambda n : setattr(self, 'text', n.get_str_value()),
            "unsubscribeButton": lambda n : setattr(self, 'unsubscribe_button', n.get_object_value(TelegramBroadcastVariant_unsubscribeButton)),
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
        writer.write_collection_of_object_values("buttons", self.buttons)
        writer.write_enum_value("channel", self.channel)
        writer.write_str_value("id", self.id)
        writer.write_object_value("imageUrl", self.image_url)
        writer.write_bool_value("linkPreview", self.link_preview)
        writer.write_str_value("text", self.text)
        writer.write_object_value("unsubscribeButton", self.unsubscribe_button)
        writer.write_additional_data_value(self.additional_data)
    

