from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .stored_whats_app_button_value import StoredWhatsAppButtonValue
    from .stored_whats_app_header_media import StoredWhatsAppHeaderMedia
    from .stored_whats_app_variable import StoredWhatsAppVariable

@dataclass
class StoredWhatsAppContent(AdditionalDataHolder, BackedModel, Parsable):
    """
    A WhatsApp message as a Broadcast keeps it: its template and the values it takes
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The body's variables, in the template's order
    body: Optional[list[StoredWhatsAppVariable]] = None
    # The suffixes of the URL buttons that take one
    buttons: Optional[list[StoredWhatsAppButtonValue]] = None
    # The file of a media header, omitted when the template has none
    header_media: Optional[StoredWhatsAppHeaderMedia] = None
    # The text header's variable, omitted when the header has none
    header_text: Optional[StoredWhatsAppVariable] = None
    # The template's language code, such as `en_US`
    template_language: Optional[str] = None
    # The template's name
    template_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> StoredWhatsAppContent:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: StoredWhatsAppContent
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return StoredWhatsAppContent()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .stored_whats_app_button_value import StoredWhatsAppButtonValue
        from .stored_whats_app_header_media import StoredWhatsAppHeaderMedia
        from .stored_whats_app_variable import StoredWhatsAppVariable

        from .stored_whats_app_button_value import StoredWhatsAppButtonValue
        from .stored_whats_app_header_media import StoredWhatsAppHeaderMedia
        from .stored_whats_app_variable import StoredWhatsAppVariable

        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_collection_of_object_values(StoredWhatsAppVariable)),
            "buttons": lambda n : setattr(self, 'buttons', n.get_collection_of_object_values(StoredWhatsAppButtonValue)),
            "headerMedia": lambda n : setattr(self, 'header_media', n.get_object_value(StoredWhatsAppHeaderMedia)),
            "headerText": lambda n : setattr(self, 'header_text', n.get_object_value(StoredWhatsAppVariable)),
            "templateLanguage": lambda n : setattr(self, 'template_language', n.get_str_value()),
            "templateName": lambda n : setattr(self, 'template_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("body", self.body)
        writer.write_collection_of_object_values("buttons", self.buttons)
        writer.write_object_value("headerMedia", self.header_media)
        writer.write_object_value("headerText", self.header_text)
        writer.write_str_value("templateLanguage", self.template_language)
        writer.write_str_value("templateName", self.template_name)
        writer.write_additional_data_value(self.additional_data)
    

