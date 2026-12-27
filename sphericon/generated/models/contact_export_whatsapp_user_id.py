from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .contact_export_whatsapp_user_id_destination import ContactExportWhatsappUserId_destination

@dataclass
class ContactExportWhatsappUserId(AdditionalDataHolder, BackedModel, Parsable):
    """
    A WhatsApp user id keyed to the contact's number (ADR 0155)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Creation timestamp
    created_at: Optional[datetime.datetime] = None
    # The number the id stands for, or its hash once its contact was erased
    destination: Optional[ContactExportWhatsappUserId_destination] = None
    # Unique identifier
    id: Optional[str] = None
    # The person's id in one WhatsApp business portfolio
    whatsapp_user_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ContactExportWhatsappUserId:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ContactExportWhatsappUserId
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ContactExportWhatsappUserId()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact_export_whatsapp_user_id_destination import ContactExportWhatsappUserId_destination

        from .contact_export_whatsapp_user_id_destination import ContactExportWhatsappUserId_destination

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "destination": lambda n : setattr(self, 'destination', n.get_object_value(ContactExportWhatsappUserId_destination)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "whatsappUserId": lambda n : setattr(self, 'whatsapp_user_id', n.get_str_value()),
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
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_object_value("destination", self.destination)
        writer.write_str_value("id", self.id)
        writer.write_str_value("whatsappUserId", self.whatsapp_user_id)
        writer.write_additional_data_value(self.additional_data)
    

