from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity_id import EntityId
    from .opt_out_via import OptOutVia
    from .opt_out_webhook_scope import OptOutWebhookScope
    from .whatsapp_unsubscribed_webhook_data_email import WhatsappUnsubscribedWebhookData_email

@dataclass
class WhatsappUnsubscribedWebhookData(AdditionalDataHolder, BackedModel, Parsable):
    """
    The data of `whatsapp.unsubscribed`
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The automationId property
    automation_id: Optional[EntityId] = None
    # The broadcastId property
    broadcast_id: Optional[EntityId] = None
    # An id: a decimal string
    contact_id: Optional[str] = None
    # The email property
    email: Optional[WhatsappUnsubscribedWebhookData_email] = None
    # The number that opted out, in E.164
    phone: Optional[str] = None
    # The Sending source left: everything, but for one chosen on the Preference page
    scope: Optional[OptOutWebhookScope] = None
    # How the person stopped
    via: Optional[OptOutVia] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsappUnsubscribedWebhookData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsappUnsubscribedWebhookData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsappUnsubscribedWebhookData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId
        from .opt_out_via import OptOutVia
        from .opt_out_webhook_scope import OptOutWebhookScope
        from .whatsapp_unsubscribed_webhook_data_email import WhatsappUnsubscribedWebhookData_email

        from .entity_id import EntityId
        from .opt_out_via import OptOutVia
        from .opt_out_webhook_scope import OptOutWebhookScope
        from .whatsapp_unsubscribed_webhook_data_email import WhatsappUnsubscribedWebhookData_email

        fields: dict[str, Callable[[Any], None]] = {
            "automationId": lambda n : setattr(self, 'automation_id', n.get_object_value(EntityId)),
            "broadcastId": lambda n : setattr(self, 'broadcast_id', n.get_object_value(EntityId)),
            "contactId": lambda n : setattr(self, 'contact_id', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_object_value(WhatsappUnsubscribedWebhookData_email)),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_object_value(OptOutWebhookScope)),
            "via": lambda n : setattr(self, 'via', n.get_enum_value(OptOutVia)),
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
        writer.write_object_value("broadcastId", self.broadcast_id)
        writer.write_str_value("contactId", self.contact_id)
        writer.write_object_value("email", self.email)
        writer.write_str_value("phone", self.phone)
        writer.write_object_value("scope", self.scope)
        writer.write_enum_value("via", self.via)
        writer.write_additional_data_value(self.additional_data)
    

