from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .contact_source_campaign_id import ContactSource_campaignId
    from .contact_source_campaign_name import ContactSource_campaignName
    from .contact_source_kind import ContactSourceKind
    from .contact_source_referrer import ContactSource_referrer
    from .contact_source_utm_content import ContactSource_utmContent
    from .contact_source_utm_medium import ContactSource_utmMedium
    from .contact_source_utm_source import ContactSource_utmSource
    from .contact_source_utm_term import ContactSource_utmTerm
    from .entity_id import EntityId

@dataclass
class ContactSource(AdditionalDataHolder, BackedModel, Parsable):
    """
    What brought a contact to the site, or the lead it left in an ad platform's form. The campaign and the UTM parameters are as the address or the platform gave them, null when not given
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The automation, for the kind `message`
    automation_id: Optional[EntityId] = None
    # The broadcast, for the kind `message`
    broadcast_id: Optional[EntityId] = None
    # The campaign's id: `utm_id` or the lead's
    campaign_id: Optional[ContactSource_campaignId] = None
    # The campaign's name: `utm_campaign` or the lead's
    campaign_name: Optional[ContactSource_campaignName] = None
    # What it is
    kind: Optional[ContactSourceKind] = None
    # When the visit started or the lead was left
    occurred_at: Optional[datetime.datetime] = None
    # The page before the visit, without its query
    referrer: Optional[ContactSource_referrer] = None
    # `utm_content`
    utm_content: Optional[ContactSource_utmContent] = None
    # `utm_medium`
    utm_medium: Optional[ContactSource_utmMedium] = None
    # `utm_source`
    utm_source: Optional[ContactSource_utmSource] = None
    # `utm_term`
    utm_term: Optional[ContactSource_utmTerm] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ContactSource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ContactSource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ContactSource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact_source_campaign_id import ContactSource_campaignId
        from .contact_source_campaign_name import ContactSource_campaignName
        from .contact_source_kind import ContactSourceKind
        from .contact_source_referrer import ContactSource_referrer
        from .contact_source_utm_content import ContactSource_utmContent
        from .contact_source_utm_medium import ContactSource_utmMedium
        from .contact_source_utm_source import ContactSource_utmSource
        from .contact_source_utm_term import ContactSource_utmTerm
        from .entity_id import EntityId

        from .contact_source_campaign_id import ContactSource_campaignId
        from .contact_source_campaign_name import ContactSource_campaignName
        from .contact_source_kind import ContactSourceKind
        from .contact_source_referrer import ContactSource_referrer
        from .contact_source_utm_content import ContactSource_utmContent
        from .contact_source_utm_medium import ContactSource_utmMedium
        from .contact_source_utm_source import ContactSource_utmSource
        from .contact_source_utm_term import ContactSource_utmTerm
        from .entity_id import EntityId

        fields: dict[str, Callable[[Any], None]] = {
            "automationId": lambda n : setattr(self, 'automation_id', n.get_object_value(EntityId)),
            "broadcastId": lambda n : setattr(self, 'broadcast_id', n.get_object_value(EntityId)),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_object_value(ContactSource_campaignId)),
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_object_value(ContactSource_campaignName)),
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(ContactSourceKind)),
            "occurredAt": lambda n : setattr(self, 'occurred_at', n.get_datetime_value()),
            "referrer": lambda n : setattr(self, 'referrer', n.get_object_value(ContactSource_referrer)),
            "utmContent": lambda n : setattr(self, 'utm_content', n.get_object_value(ContactSource_utmContent)),
            "utmMedium": lambda n : setattr(self, 'utm_medium', n.get_object_value(ContactSource_utmMedium)),
            "utmSource": lambda n : setattr(self, 'utm_source', n.get_object_value(ContactSource_utmSource)),
            "utmTerm": lambda n : setattr(self, 'utm_term', n.get_object_value(ContactSource_utmTerm)),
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
        writer.write_object_value("campaignId", self.campaign_id)
        writer.write_object_value("campaignName", self.campaign_name)
        writer.write_enum_value("kind", self.kind)
        writer.write_datetime_value("occurredAt", self.occurred_at)
        writer.write_object_value("referrer", self.referrer)
        writer.write_object_value("utmContent", self.utm_content)
        writer.write_object_value("utmMedium", self.utm_medium)
        writer.write_object_value("utmSource", self.utm_source)
        writer.write_object_value("utmTerm", self.utm_term)
        writer.write_additional_data_value(self.additional_data)
    

