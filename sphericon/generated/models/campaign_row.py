from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .campaign_amount import CampaignAmount
    from .campaign_overlap import CampaignOverlap
    from .campaign_row_campaign_id import CampaignRow_campaignId
    from .campaign_row_campaign_name import CampaignRow_campaignName
    from .campaign_row_clicks import CampaignRow_clicks
    from .campaign_row_impressions import CampaignRow_impressions
    from .campaign_row_kind import CampaignRowKind
    from .campaign_row_return_on_ad_spend import CampaignRow_returnOnAdSpend
    from .money_amount import MoneyAmount

@dataclass
class CampaignRow(AdditionalDataHolder, BackedModel, Parsable):
    """
    A row of the report of campaigns
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The campaign's id at its platform; null when only its name is known, or the row is of no campaign
    campaign_id: Optional[CampaignRow_campaignId] = None
    # The campaign's name; null when only its id is known, or the row is of no campaign
    campaign_name: Optional[CampaignRow_campaignName] = None
    # How often the ads were clicked, as far as known; null when unknown
    clicks: Optional[CampaignRow_clicks] = None
    # Spend ÷ new buyers, in the Reporting currency; null with no new buyer, or unless all the spend is in it
    cost_of_new_buyer: Optional[MoneyAmount] = None
    # How often the ads were shown, as far as known; null when unknown
    impressions: Optional[CampaignRow_impressions] = None
    # What a row of the report of campaigns is of
    kind: Optional[CampaignRowKind] = None
    # Several campaigns have this name, and visits gave it without `utm_id`. What came by it is in the row of thename; with an Order there, `costOfNewBuyer` and `returnOnAdSpend` of all of them are null. Add `utm_id` to the links
    name_shared: Optional[bool] = None
    # Contacts whose first Order ever was placed in the period
    new_buyers: Optional[int] = None
    # Contacts whose first source came in the period
    new_contacts: Optional[int] = None
    # Orders placed in the period, in the Reporting currency
    orders: Optional[int] = None
    # The spend may be counted twice on these days; null with none
    overlap: Optional[CampaignOverlap] = None
    # Revenue ÷ spend; null unless all the spend is in the Reporting currency and above zero
    return_on_ad_spend: Optional[CampaignRow_returnOnAdSpend] = None
    # What those Orders came to, less their refunds and cancellations to date, in the Reporting currency
    revenue: Optional[str] = None
    # What was spent, by currency. Empty when unknown, which is not zero.
    spend: Optional[list[CampaignAmount]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_amount import CampaignAmount
        from .campaign_overlap import CampaignOverlap
        from .campaign_row_campaign_id import CampaignRow_campaignId
        from .campaign_row_campaign_name import CampaignRow_campaignName
        from .campaign_row_clicks import CampaignRow_clicks
        from .campaign_row_impressions import CampaignRow_impressions
        from .campaign_row_kind import CampaignRowKind
        from .campaign_row_return_on_ad_spend import CampaignRow_returnOnAdSpend
        from .money_amount import MoneyAmount

        from .campaign_amount import CampaignAmount
        from .campaign_overlap import CampaignOverlap
        from .campaign_row_campaign_id import CampaignRow_campaignId
        from .campaign_row_campaign_name import CampaignRow_campaignName
        from .campaign_row_clicks import CampaignRow_clicks
        from .campaign_row_impressions import CampaignRow_impressions
        from .campaign_row_kind import CampaignRowKind
        from .campaign_row_return_on_ad_spend import CampaignRow_returnOnAdSpend
        from .money_amount import MoneyAmount

        fields: dict[str, Callable[[Any], None]] = {
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_object_value(CampaignRow_campaignId)),
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_object_value(CampaignRow_campaignName)),
            "clicks": lambda n : setattr(self, 'clicks', n.get_object_value(CampaignRow_clicks)),
            "costOfNewBuyer": lambda n : setattr(self, 'cost_of_new_buyer', n.get_object_value(MoneyAmount)),
            "impressions": lambda n : setattr(self, 'impressions', n.get_object_value(CampaignRow_impressions)),
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(CampaignRowKind)),
            "nameShared": lambda n : setattr(self, 'name_shared', n.get_bool_value()),
            "newBuyers": lambda n : setattr(self, 'new_buyers', n.get_int_value()),
            "newContacts": lambda n : setattr(self, 'new_contacts', n.get_int_value()),
            "orders": lambda n : setattr(self, 'orders', n.get_int_value()),
            "overlap": lambda n : setattr(self, 'overlap', n.get_object_value(CampaignOverlap)),
            "returnOnAdSpend": lambda n : setattr(self, 'return_on_ad_spend', n.get_object_value(CampaignRow_returnOnAdSpend)),
            "revenue": lambda n : setattr(self, 'revenue', n.get_str_value()),
            "spend": lambda n : setattr(self, 'spend', n.get_collection_of_object_values(CampaignAmount)),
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
        writer.write_object_value("campaignId", self.campaign_id)
        writer.write_object_value("campaignName", self.campaign_name)
        writer.write_object_value("clicks", self.clicks)
        writer.write_object_value("costOfNewBuyer", self.cost_of_new_buyer)
        writer.write_object_value("impressions", self.impressions)
        writer.write_enum_value("kind", self.kind)
        writer.write_bool_value("nameShared", self.name_shared)
        writer.write_int_value("newBuyers", self.new_buyers)
        writer.write_int_value("newContacts", self.new_contacts)
        writer.write_int_value("orders", self.orders)
        writer.write_object_value("overlap", self.overlap)
        writer.write_object_value("returnOnAdSpend", self.return_on_ad_spend)
        writer.write_str_value("revenue", self.revenue)
        writer.write_collection_of_object_values("spend", self.spend)
        writer.write_additional_data_value(self.additional_data)
    

