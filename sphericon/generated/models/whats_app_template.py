from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .whats_app_template_body import WhatsAppTemplateBody
    from .whats_app_template_button import WhatsAppTemplateButton
    from .whats_app_template_header import WhatsAppTemplateHeader

@dataclass
class WhatsAppTemplate(AdditionalDataHolder, BackedModel, Parsable):
    """
    An approved marketing template of a number's Messaging account
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The body
    body: Optional[WhatsAppTemplateBody] = None
    # The buttons, in their order
    buttons: Optional[list[WhatsAppTemplateButton]] = None
    # The footer's text, empty when it has none
    footer: Optional[str] = None
    # The header, null when it has none
    header: Optional[WhatsAppTemplateHeader] = None
    # Its language code
    language: Optional[str] = None
    # The template's name
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppTemplate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppTemplate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppTemplate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .whats_app_template_body import WhatsAppTemplateBody
        from .whats_app_template_button import WhatsAppTemplateButton
        from .whats_app_template_header import WhatsAppTemplateHeader

        from .whats_app_template_body import WhatsAppTemplateBody
        from .whats_app_template_button import WhatsAppTemplateButton
        from .whats_app_template_header import WhatsAppTemplateHeader

        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_object_value(WhatsAppTemplateBody)),
            "buttons": lambda n : setattr(self, 'buttons', n.get_collection_of_object_values(WhatsAppTemplateButton)),
            "footer": lambda n : setattr(self, 'footer', n.get_str_value()),
            "header": lambda n : setattr(self, 'header', n.get_object_value(WhatsAppTemplateHeader)),
            "language": lambda n : setattr(self, 'language', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_object_value("body", self.body)
        writer.write_collection_of_object_values("buttons", self.buttons)
        writer.write_str_value("footer", self.footer)
        writer.write_object_value("header", self.header)
        writer.write_str_value("language", self.language)
        writer.write_str_value("name", self.name)
        writer.write_additional_data_value(self.additional_data)
    

