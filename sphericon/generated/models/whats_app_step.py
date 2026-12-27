from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .entity_id import EntityId
    from .stored_whats_app_content import StoredWhatsAppContent
    from .whats_app_step_type import WhatsAppStep_type

@dataclass
class WhatsAppStep(AdditionalDataHolder, BackedModel, Parsable):
    """
    A Step that sends a WhatsApp message through the Integration it names
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The template and its values; null while none is chosen. Besides the Contact's fields a value binds `event.action`, `event.properties` and `unsubscribe_url`
    content: Optional[StoredWhatsAppContent] = None
    # The Step's id
    id: Optional[UUID] = None
    # The Integration the Step sends through, of the WhatsApp Channel; null is the Channel's default
    integration_id: Optional[EntityId] = None
    # The type property
    type: Optional[WhatsAppStep_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppStep:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppStep
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppStep()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId
        from .stored_whats_app_content import StoredWhatsAppContent
        from .whats_app_step_type import WhatsAppStep_type

        from .entity_id import EntityId
        from .stored_whats_app_content import StoredWhatsAppContent
        from .whats_app_step_type import WhatsAppStep_type

        fields: dict[str, Callable[[Any], None]] = {
            "content": lambda n : setattr(self, 'content', n.get_object_value(StoredWhatsAppContent)),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "integrationId": lambda n : setattr(self, 'integration_id', n.get_object_value(EntityId)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(WhatsAppStep_type)),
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
        writer.write_object_value("content", self.content)
        writer.write_uuid_value("id", self.id)
        writer.write_object_value("integrationId", self.integration_id)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

