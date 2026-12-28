from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PathPreviewWhatsApp(AdditionalDataHolder, BackedModel, Parsable):
    """
    The WhatsApp template message a send Step would send: the values rendered for the Contact. Meta keeps the template's text, which the Integration's template list reads.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The values of the body's variables, in the content's order
    body: Optional[list[str]] = None
    # The suffixes of the URL buttons that take one, in the content's order. A full link of a button whose `tracksSuffix` is set is the page the button opens: a send puts a short link in its place
    buttons: Optional[list[str]] = None
    # The media header's URL, empty when there is none
    header_media_url: Optional[str] = None
    # The value of the text header's variable, empty when there is none
    header_text: Optional[str] = None
    # The Integration the message would go through, omitted when the Workspace is held or has none for WhatsApp
    integration_id: Optional[str] = None
    # The template's language code, such as `en_US`
    template_language: Optional[str] = None
    # The template's name
    template_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PathPreviewWhatsApp:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PathPreviewWhatsApp
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PathPreviewWhatsApp()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_collection_of_primitive_values(str)),
            "buttons": lambda n : setattr(self, 'buttons', n.get_collection_of_primitive_values(str)),
            "headerMediaUrl": lambda n : setattr(self, 'header_media_url', n.get_str_value()),
            "headerText": lambda n : setattr(self, 'header_text', n.get_str_value()),
            "integrationId": lambda n : setattr(self, 'integration_id', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("body", self.body)
        writer.write_collection_of_primitive_values("buttons", self.buttons)
        writer.write_str_value("headerMediaUrl", self.header_media_url)
        writer.write_str_value("headerText", self.header_text)
        writer.write_str_value("integrationId", self.integration_id)
        writer.write_str_value("templateLanguage", self.template_language)
        writer.write_str_value("templateName", self.template_name)
        writer.write_additional_data_value(self.additional_data)
    

