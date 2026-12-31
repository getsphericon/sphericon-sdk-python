from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .telegram_button_input import TelegramButtonInput
    from .update_telegram_broadcast_variant_input_channel import UpdateTelegramBroadcastVariantInput_channel

@dataclass
class UpdateTelegramBroadcastVariantInput(BackedModel, Parsable):
    """
    The Variant of a Telegram Broadcast as an update writes it: an omitted field keeps its value
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Up to 8 link buttons under the message, one per row, in order. An empty list removes them.
    buttons: Optional[list[TelegramButtonInput]] = None
    # The Channel the content is for: the Broadcast's own, which an update cannot change
    channel: Optional[UpdateTelegramBroadcastVariantInput_channel] = None
    # The id of the Variant to write; omitted is the Variant at its place in the list when no Variant names an id, else a new one. An id the Broadcast has no Variant of is refused with 400.
    id: Optional[str] = None
    # An https image sent with the message; the text becomes its caption, of at most 1024 characters as written. An empty string removes the image.
    image_url: Optional[str] = None
    # Whether a link in the text unfolds a preview. On when omitted; no effect with an image.
    link_preview: Optional[bool] = None
    # The message text in Telegram's HTML subset (b, i, u, s, a, code, pre, tg-spoiler, blockquote) with Liquid merge tags, at most 4096 characters as written (Schedule refuses a longer one). Nothing is appended to it.
    text: Optional[str] = None
    # The label of an unsubscribe button under the message, up to 64 characters. Pressing it is the person's Channel-wide Telegram opt-out. An empty string removes the button.
    unsubscribe_button: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateTelegramBroadcastVariantInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateTelegramBroadcastVariantInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateTelegramBroadcastVariantInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .telegram_button_input import TelegramButtonInput
        from .update_telegram_broadcast_variant_input_channel import UpdateTelegramBroadcastVariantInput_channel

        from .telegram_button_input import TelegramButtonInput
        from .update_telegram_broadcast_variant_input_channel import UpdateTelegramBroadcastVariantInput_channel

        fields: dict[str, Callable[[Any], None]] = {
            "buttons": lambda n : setattr(self, 'buttons', n.get_collection_of_object_values(TelegramButtonInput)),
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(UpdateTelegramBroadcastVariantInput_channel)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "imageUrl": lambda n : setattr(self, 'image_url', n.get_str_value()),
            "linkPreview": lambda n : setattr(self, 'link_preview', n.get_bool_value()),
            "text": lambda n : setattr(self, 'text', n.get_str_value()),
            "unsubscribeButton": lambda n : setattr(self, 'unsubscribe_button', n.get_str_value()),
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
        writer.write_str_value("imageUrl", self.image_url)
        writer.write_bool_value("linkPreview", self.link_preview)
        writer.write_str_value("text", self.text)
        writer.write_str_value("unsubscribeButton", self.unsubscribe_button)
    

