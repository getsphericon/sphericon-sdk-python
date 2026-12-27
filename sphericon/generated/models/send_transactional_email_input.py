from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .email_attachment_input import EmailAttachmentInput
    from .json_object import JsonObject

@dataclass
class SendTransactionalEmailInput(BackedModel, Parsable):
    """
    Send a single transactional email by rendering a referenced template.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Track opens and clicks of this message (default false). The email then carries an openpixel and its links are rewritten; it stays transactional: no unsubscribe link, the sameeligibility and Suppression. Events attach to the Contact the address resolves to, elseare kept by address.
    track: Optional[bool] = False
    # Files sent with the email. They are not kept: the Message does not name them
    attachments: Optional[list[EmailAttachmentInput]] = None
    # Addresses that get a copy no other recipient sees, under the rules of `cc`
    bcc: Optional[list[str]] = None
    # Addresses that get a copy and that every recipient sees. The Message is the destination'salone and names no copy. A copy to an address in Suppression is left out and the rest goes; asuppressed `destination` sends nothing to anyone. Copies cannot go with `track`, which could nottell who opened the email.
    cc: Optional[list[str]] = None
    # The destination email address
    destination: Optional[str] = None
    # Where a reply goes; left out, the Sending domain's default Reply-To
    reply_to: Optional[str] = None
    # The Template to render at send time (bound by reference, not copied)
    template_id: Optional[str] = None
    # Per-call variables merged into the template's subject and body (Liquid `{{ }}`)
    variables: Optional[JsonObject] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SendTransactionalEmailInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SendTransactionalEmailInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SendTransactionalEmailInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .email_attachment_input import EmailAttachmentInput
        from .json_object import JsonObject

        from .email_attachment_input import EmailAttachmentInput
        from .json_object import JsonObject

        fields: dict[str, Callable[[Any], None]] = {
            "attachments": lambda n : setattr(self, 'attachments', n.get_collection_of_object_values(EmailAttachmentInput)),
            "bcc": lambda n : setattr(self, 'bcc', n.get_collection_of_primitive_values(str)),
            "cc": lambda n : setattr(self, 'cc', n.get_collection_of_primitive_values(str)),
            "destination": lambda n : setattr(self, 'destination', n.get_str_value()),
            "replyTo": lambda n : setattr(self, 'reply_to', n.get_str_value()),
            "templateId": lambda n : setattr(self, 'template_id', n.get_str_value()),
            "track": lambda n : setattr(self, 'track', n.get_bool_value()),
            "variables": lambda n : setattr(self, 'variables', n.get_object_value(JsonObject)),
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
        writer.write_collection_of_object_values("attachments", self.attachments)
        writer.write_collection_of_primitive_values("bcc", self.bcc)
        writer.write_collection_of_primitive_values("cc", self.cc)
        writer.write_str_value("destination", self.destination)
        writer.write_str_value("replyTo", self.reply_to)
        writer.write_str_value("templateId", self.template_id)
        writer.write_bool_value("track", self.track)
        writer.write_object_value("variables", self.variables)
    

