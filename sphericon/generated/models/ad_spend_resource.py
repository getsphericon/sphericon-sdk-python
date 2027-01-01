from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_origin import AdSpendOrigin
    from .ad_spend_resource_account_id import AdSpendResource_accountId
    from .ad_spend_resource_campaign_id import AdSpendResource_campaignId
    from .ad_spend_resource_campaign_name import AdSpendResource_campaignName
    from .ad_spend_resource_clicks import AdSpendResource_clicks
    from .ad_spend_resource_impressions import AdSpendResource_impressions

@dataclass
class AdSpendResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    What one advertising campaign spent on one day, as one origin gave it
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The ad account; null when the origin named none
    account_id: Optional[AdSpendResource_accountId] = None
    # The campaign's id at its platform; null when the origin gave only the name
    campaign_id: Optional[AdSpendResource_campaignId] = None
    # The campaign's name; null when the origin gave only the id
    campaign_name: Optional[AdSpendResource_campaignName] = None
    # How often the ads were clicked; null when unknown
    clicks: Optional[AdSpendResource_clicks] = None
    # Creation timestamp
    created_at: Optional[datetime.datetime] = None
    # The currency of `spend`
    currency: Optional[str] = None
    # The day, in the ad account's own time zone
    day: Optional[datetime.date] = None
    # Unique identifier: it stays when the row is sent again
    id: Optional[str] = None
    # How often the ads were shown; null when unknown
    impressions: Optional[AdSpendResource_impressions] = None
    # Where the row came from. Rows of two origins stand side by side, unless a Connection replaces the others
    origin: Optional[AdSpendOrigin] = None
    # What the campaign spent that day
    spend: Optional[str] = None
    # Last update timestamp
    updated_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_origin import AdSpendOrigin
        from .ad_spend_resource_account_id import AdSpendResource_accountId
        from .ad_spend_resource_campaign_id import AdSpendResource_campaignId
        from .ad_spend_resource_campaign_name import AdSpendResource_campaignName
        from .ad_spend_resource_clicks import AdSpendResource_clicks
        from .ad_spend_resource_impressions import AdSpendResource_impressions

        from .ad_spend_origin import AdSpendOrigin
        from .ad_spend_resource_account_id import AdSpendResource_accountId
        from .ad_spend_resource_campaign_id import AdSpendResource_campaignId
        from .ad_spend_resource_campaign_name import AdSpendResource_campaignName
        from .ad_spend_resource_clicks import AdSpendResource_clicks
        from .ad_spend_resource_impressions import AdSpendResource_impressions

        fields: dict[str, Callable[[Any], None]] = {
            "accountId": lambda n : setattr(self, 'account_id', n.get_object_value(AdSpendResource_accountId)),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_object_value(AdSpendResource_campaignId)),
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_object_value(AdSpendResource_campaignName)),
            "clicks": lambda n : setattr(self, 'clicks', n.get_object_value(AdSpendResource_clicks)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "day": lambda n : setattr(self, 'day', n.get_date_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "impressions": lambda n : setattr(self, 'impressions', n.get_object_value(AdSpendResource_impressions)),
            "origin": lambda n : setattr(self, 'origin', n.get_enum_value(AdSpendOrigin)),
            "spend": lambda n : setattr(self, 'spend', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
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
        writer.write_object_value("accountId", self.account_id)
        writer.write_object_value("campaignId", self.campaign_id)
        writer.write_object_value("campaignName", self.campaign_name)
        writer.write_object_value("clicks", self.clicks)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("currency", self.currency)
        writer.write_date_value("day", self.day)
        writer.write_str_value("id", self.id)
        writer.write_object_value("impressions", self.impressions)
        writer.write_enum_value("origin", self.origin)
        writer.write_str_value("spend", self.spend)
        writer.write_datetime_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

