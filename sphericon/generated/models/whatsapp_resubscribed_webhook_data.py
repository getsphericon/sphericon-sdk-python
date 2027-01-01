from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity_id import EntityId
    from .sending_source_kind import SendingSourceKind
    from .whatsapp_resubscribed_webhook_data_email import WhatsappResubscribedWebhookData_email

@dataclass
class WhatsappResubscribedWebhookData(AdditionalDataHolder, BackedModel, Parsable):
    """
    The data of `whatsapp.resubscribed`
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The automationId property
    automation_id: Optional[EntityId] = None
    # An id: a decimal string
    contact_id: Optional[str] = None
    # The email property
    email: Optional[WhatsappResubscribedWebhookData_email] = None
    # The observedAt property
    observed_at: Optional[datetime.datetime] = None
    # The number that returned, in E.164
    phone: Optional[str] = None
    # The Sending source the person returned to
    source: Optional[SendingSourceKind] = None
    # The topicId property
    topic_id: Optional[EntityId] = None
    # How the person returned
    via: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsappResubscribedWebhookData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsappResubscribedWebhookData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsappResubscribedWebhookData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId
        from .sending_source_kind import SendingSourceKind
        from .whatsapp_resubscribed_webhook_data_email import WhatsappResubscribedWebhookData_email

        from .entity_id import EntityId
        from .sending_source_kind import SendingSourceKind
        from .whatsapp_resubscribed_webhook_data_email import WhatsappResubscribedWebhookData_email

        fields: dict[str, Callable[[Any], None]] = {
            "automationId": lambda n : setattr(self, 'automation_id', n.get_object_value(EntityId)),
            "contactId": lambda n : setattr(self, 'contact_id', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_object_value(WhatsappResubscribedWebhookData_email)),
            "observedAt": lambda n : setattr(self, 'observed_at', n.get_datetime_value()),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "source": lambda n : setattr(self, 'source', n.get_enum_value(SendingSourceKind)),
            "topicId": lambda n : setattr(self, 'topic_id', n.get_object_value(EntityId)),
            "via": lambda n : setattr(self, 'via', n.get_str_value()),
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
        writer.write_object_value("automationId", self.automation_id)
        writer.write_str_value("contactId", self.contact_id)
        writer.write_object_value("email", self.email)
        writer.write_datetime_value("observedAt", self.observed_at)
        writer.write_str_value("phone", self.phone)
        writer.write_enum_value("source", self.source)
        writer.write_object_value("topicId", self.topic_id)
        writer.write_str_value("via", self.via)
        writer.write_additional_data_value(self.additional_data)
    

