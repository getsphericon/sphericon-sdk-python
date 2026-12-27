from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class EmailAttachmentInput(BackedModel, Parsable):
    """
    A file sent with a transactional email
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The file, in base64. The files of one email are at most 2 MiB together, before base64
    content: Optional[bytes] = None
    # The file's media type; left out, it is told from the name's extension
    content_type: Optional[str] = None
    # The file's name as the recipient sees it, at most 255 bytes in UTF-8. A type mailbox providers refuse, such as a programor a script (`.exe`, `.js`), is refused (400)
    filename: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EmailAttachmentInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EmailAttachmentInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EmailAttachmentInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "content": lambda n : setattr(self, 'content', n.get_bytes_value()),
            "contentType": lambda n : setattr(self, 'content_type', n.get_str_value()),
            "filename": lambda n : setattr(self, 'filename', n.get_str_value()),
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
        writer.write_bytes_value("content", self.content)
        writer.write_str_value("contentType", self.content_type)
        writer.write_str_value("filename", self.filename)
    

