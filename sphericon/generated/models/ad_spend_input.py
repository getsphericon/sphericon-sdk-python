from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_campaign_name import AdCampaignName
    from .ad_platform_id import AdPlatformId
    from .ad_spend_count import AdSpendCount

@dataclass
class AdSpendInput(BackedModel, Parsable):
    """
    What one campaign spent on one day. The account, the campaign and the day name the row: sent again,it replaces the one before whole
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The ad account, when you know it. It is a part of the row's name: send it always or never
    account_id: Optional[AdPlatformId] = None
    # The campaign's id at its platform, which names the campaign. Send it whenever you know it: acampaign can be renamed
    campaign_id: Optional[AdPlatformId] = None
    # The campaign's name. Without `campaignId` it names the campaign, letter for letter: a row with an idand the same name is the same campaign, and the one sent last replaces the other. A name thatseveral ids have that day is refused
    campaign_name: Optional[AdCampaignName] = None
    # How often the ads were clicked; unknown when omitted
    clicks: Optional[AdSpendCount] = None
    # The currency of `spend`
    currency: Optional[str] = None
    # The day, in the ad account's own time zone
    day: Optional[datetime.date] = None
    # How often the ads were shown; unknown when omitted
    impressions: Optional[AdSpendCount] = None
    # What the campaign spent that day, a decimal in the main unit of the currency with no more placesthan the currency has: `12.50` for USD, `1250` for JPY. Never negative
    spend: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_campaign_name import AdCampaignName
        from .ad_platform_id import AdPlatformId
        from .ad_spend_count import AdSpendCount

        from .ad_campaign_name import AdCampaignName
        from .ad_platform_id import AdPlatformId
        from .ad_spend_count import AdSpendCount

        fields: dict[str, Callable[[Any], None]] = {
            "accountId": lambda n : setattr(self, 'account_id', n.get_object_value(AdPlatformId)),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_object_value(AdPlatformId)),
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_object_value(AdCampaignName)),
            "clicks": lambda n : setattr(self, 'clicks', n.get_object_value(AdSpendCount)),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "day": lambda n : setattr(self, 'day', n.get_date_value()),
            "impressions": lambda n : setattr(self, 'impressions', n.get_object_value(AdSpendCount)),
            "spend": lambda n : setattr(self, 'spend', n.get_str_value()),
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
        writer.write_str_value("currency", self.currency)
        writer.write_date_value("day", self.day)
        writer.write_object_value("impressions", self.impressions)
        writer.write_str_value("spend", self.spend)
    

