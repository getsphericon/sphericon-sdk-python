from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class UntaggedPaidVisits(AdditionalDataHolder, BackedModel, Parsable):
    """
    Paid visits of one tagging that came without a `utm_id`
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # `utm_campaign`, empty when the address had none
    campaign: Optional[str] = None
    # `gclid`, `msclkid` or `ttclid` when the ad's platform added that click ID, else empty
    click_id: Optional[str] = None
    # The lastAt property
    last_at: Optional[datetime.datetime] = None
    # `utm_medium`, empty when the address had none
    medium: Optional[str] = None
    # `utm_source`, empty when the address had none
    source: Optional[str] = None
    # The visits property
    visits: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UntaggedPaidVisits:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UntaggedPaidVisits
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UntaggedPaidVisits()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "campaign": lambda n : setattr(self, 'campaign', n.get_str_value()),
            "clickId": lambda n : setattr(self, 'click_id', n.get_str_value()),
            "lastAt": lambda n : setattr(self, 'last_at', n.get_datetime_value()),
            "medium": lambda n : setattr(self, 'medium', n.get_str_value()),
            "source": lambda n : setattr(self, 'source', n.get_str_value()),
            "visits": lambda n : setattr(self, 'visits', n.get_int_value()),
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
        writer.write_str_value("campaign", self.campaign)
        writer.write_str_value("clickId", self.click_id)
        writer.write_datetime_value("lastAt", self.last_at)
        writer.write_str_value("medium", self.medium)
        writer.write_str_value("source", self.source)
        writer.write_int_value("visits", self.visits)
        writer.write_additional_data_value(self.additional_data)
    

