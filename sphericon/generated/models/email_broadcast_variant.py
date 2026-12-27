from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .email_block import EmailBlock
    from .email_broadcast_variant_channel import EmailBroadcastVariant_channel
    from .email_broadcast_variant_from_name import EmailBroadcastVariant_fromName
    from .message_style import MessageStyle

@dataclass
class EmailBroadcastVariant(AdditionalDataHolder, BackedModel, Parsable):
    """
    A Variant of an Email Broadcast as stored: Email's content (ADR 0152)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # HTML body with Liquid merge tags: the server's render of `doc` in `style` with `previewText` as its preheader, empty while `doc` is null
    body: Optional[str] = None
    # The Channel the content is for
    channel: Optional[EmailBroadcastVariant_channel] = None
    # The message's document of Email blocks the body is rendered from (ADR 0218); null while nothing is written
    doc: Optional[list[EmailBlock]] = None
    # Sender display name (defaults to the integration's)
    from_name: Optional[EmailBroadcastVariant_fromName] = None
    # The Variant's id, which an update may send back
    id: Optional[str] = None
    # The line an inbox shows after the subject; empty for none
    preview_text: Optional[str] = None
    # The message's style, copied from the Brand kit when the broadcast was made
    style: Optional[MessageStyle] = None
    # Email subject line
    subject: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EmailBroadcastVariant:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EmailBroadcastVariant
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EmailBroadcastVariant()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .email_block import EmailBlock
        from .email_broadcast_variant_channel import EmailBroadcastVariant_channel
        from .email_broadcast_variant_from_name import EmailBroadcastVariant_fromName
        from .message_style import MessageStyle

        from .email_block import EmailBlock
        from .email_broadcast_variant_channel import EmailBroadcastVariant_channel
        from .email_broadcast_variant_from_name import EmailBroadcastVariant_fromName
        from .message_style import MessageStyle

        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_str_value()),
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(EmailBroadcastVariant_channel)),
            "doc": lambda n : setattr(self, 'doc', n.get_collection_of_object_values(EmailBlock)),
            "fromName": lambda n : setattr(self, 'from_name', n.get_object_value(EmailBroadcastVariant_fromName)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "previewText": lambda n : setattr(self, 'preview_text', n.get_str_value()),
            "style": lambda n : setattr(self, 'style', n.get_object_value(MessageStyle)),
            "subject": lambda n : setattr(self, 'subject', n.get_str_value()),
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
        writer.write_str_value("body", self.body)
        writer.write_enum_value("channel", self.channel)
        writer.write_collection_of_object_values("doc", self.doc)
        writer.write_object_value("fromName", self.from_name)
        writer.write_str_value("id", self.id)
        writer.write_str_value("previewText", self.preview_text)
        writer.write_object_value("style", self.style)
        writer.write_str_value("subject", self.subject)
        writer.write_additional_data_value(self.additional_data)
    

