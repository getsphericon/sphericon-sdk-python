from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .whats_app_media_kind import WhatsAppMediaKind
    from .whats_app_template_variable import WhatsAppTemplateVariable

@dataclass
class WhatsAppTemplateHeader(AdditionalDataHolder, BackedModel, Parsable):
    """
    A template's header: a text, or a file of `mediaKind`
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The kind of file a media header takes, null for a text header
    media_kind: Optional[WhatsAppMediaKind] = None
    # The header's text, empty for a media header
    text: Optional[str] = None
    # The text's variable
    variables: Optional[list[WhatsAppTemplateVariable]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppTemplateHeader:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppTemplateHeader
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppTemplateHeader()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .whats_app_media_kind import WhatsAppMediaKind
        from .whats_app_template_variable import WhatsAppTemplateVariable

        from .whats_app_media_kind import WhatsAppMediaKind
        from .whats_app_template_variable import WhatsAppTemplateVariable

        fields: dict[str, Callable[[Any], None]] = {
            "mediaKind": lambda n : setattr(self, 'media_kind', n.get_enum_value(WhatsAppMediaKind)),
            "text": lambda n : setattr(self, 'text', n.get_str_value()),
            "variables": lambda n : setattr(self, 'variables', n.get_collection_of_object_values(WhatsAppTemplateVariable)),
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
        writer.write_enum_value("mediaKind", self.media_kind)
        writer.write_str_value("text", self.text)
        writer.write_collection_of_object_values("variables", self.variables)
        writer.write_additional_data_value(self.additional_data)
    

