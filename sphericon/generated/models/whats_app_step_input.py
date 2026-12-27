from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .entity_id import EntityId
    from .whats_app_content import WhatsAppContent
    from .whats_app_step_input_type import WhatsAppStepInput_type

@dataclass
class WhatsAppStepInput(BackedModel, Parsable):
    """
    A Step that sends a WhatsApp message, as a request writes it
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The template and its values, as on a stored WhatsApp Step; null or omitted while none is chosen. Publish refuses a template Meta does not offer as written: not chosen, gone, unapproved, not marketing, or with a variable unmapped or a button URL since changed.
    content: Optional[WhatsAppContent] = None
    # The Step's id; omitted, the Step is given one
    id: Optional[UUID] = None
    # The Integration the Step sends through, of the WhatsApp Channel; null or omitted is the Channel's default
    integration_id: Optional[EntityId] = None
    # The type property
    type: Optional[WhatsAppStepInput_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppStepInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppStepInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppStepInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId
        from .whats_app_content import WhatsAppContent
        from .whats_app_step_input_type import WhatsAppStepInput_type

        from .entity_id import EntityId
        from .whats_app_content import WhatsAppContent
        from .whats_app_step_input_type import WhatsAppStepInput_type

        fields: dict[str, Callable[[Any], None]] = {
            "content": lambda n : setattr(self, 'content', n.get_object_value(WhatsAppContent)),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "integrationId": lambda n : setattr(self, 'integration_id', n.get_object_value(EntityId)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(WhatsAppStepInput_type)),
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
    

