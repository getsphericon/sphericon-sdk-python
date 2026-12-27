from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .whatsapp_number_changed_webhook_data_email import WhatsappNumberChangedWebhookData_email
    from .whatsapp_number_changed_webhook_data_new_phone import WhatsappNumberChangedWebhookData_newPhone

@dataclass
class WhatsappNumberChangedWebhookData(AdditionalDataHolder, BackedModel, Parsable):
    """
    The data of `whatsapp.number_changed` (ADR 0155)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # An id: a decimal string
    contact_id: Optional[str] = None
    # The email property
    email: Optional[WhatsappNumberChangedWebhookData_email] = None
    # The number the person has now, in E.164; null when WhatsApp did not tell it
    new_phone: Optional[WhatsappNumberChangedWebhookData_newPhone] = None
    # The observedAt property
    observed_at: Optional[datetime.datetime] = None
    # The number the person had before, in E.164: the Contact's, which keeps its consent
    old_phone: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsappNumberChangedWebhookData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsappNumberChangedWebhookData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsappNumberChangedWebhookData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .whatsapp_number_changed_webhook_data_email import WhatsappNumberChangedWebhookData_email
        from .whatsapp_number_changed_webhook_data_new_phone import WhatsappNumberChangedWebhookData_newPhone

        from .whatsapp_number_changed_webhook_data_email import WhatsappNumberChangedWebhookData_email
        from .whatsapp_number_changed_webhook_data_new_phone import WhatsappNumberChangedWebhookData_newPhone

        fields: dict[str, Callable[[Any], None]] = {
            "contactId": lambda n : setattr(self, 'contact_id', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_object_value(WhatsappNumberChangedWebhookData_email)),
            "newPhone": lambda n : setattr(self, 'new_phone', n.get_object_value(WhatsappNumberChangedWebhookData_newPhone)),
            "observedAt": lambda n : setattr(self, 'observed_at', n.get_datetime_value()),
            "oldPhone": lambda n : setattr(self, 'old_phone', n.get_str_value()),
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
        writer.write_str_value("contactId", self.contact_id)
        writer.write_object_value("email", self.email)
        writer.write_object_value("newPhone", self.new_phone)
        writer.write_datetime_value("observedAt", self.observed_at)
        writer.write_str_value("oldPhone", self.old_phone)
        writer.write_additional_data_value(self.additional_data)
    

