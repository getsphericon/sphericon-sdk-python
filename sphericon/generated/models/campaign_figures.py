from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .campaign_amount import CampaignAmount
    from .campaign_figures_clicks import CampaignFigures_clicks
    from .campaign_figures_impressions import CampaignFigures_impressions

@dataclass
class CampaignFigures(AdditionalDataHolder, BackedModel, Parsable):
    """
    What campaigns cost and brought in the period
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # How often the ads were clicked, as far as known; null when unknown
    clicks: Optional[CampaignFigures_clicks] = None
    # How often the ads were shown, as far as known; null when unknown
    impressions: Optional[CampaignFigures_impressions] = None
    # Contacts whose first Order ever was placed in the period
    new_buyers: Optional[int] = None
    # Contacts whose first source came in the period
    new_contacts: Optional[int] = None
    # Orders placed in the period, in the Reporting currency
    orders: Optional[int] = None
    # What those Orders came to, less their refunds and cancellations to date, in the Reporting currency
    revenue: Optional[str] = None
    # What was spent, by currency. Empty when unknown, which is not zero.
    spend: Optional[list[CampaignAmount]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignFigures:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignFigures
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignFigures()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_amount import CampaignAmount
        from .campaign_figures_clicks import CampaignFigures_clicks
        from .campaign_figures_impressions import CampaignFigures_impressions

        from .campaign_amount import CampaignAmount
        from .campaign_figures_clicks import CampaignFigures_clicks
        from .campaign_figures_impressions import CampaignFigures_impressions

        fields: dict[str, Callable[[Any], None]] = {
            "clicks": lambda n : setattr(self, 'clicks', n.get_object_value(CampaignFigures_clicks)),
            "impressions": lambda n : setattr(self, 'impressions', n.get_object_value(CampaignFigures_impressions)),
            "newBuyers": lambda n : setattr(self, 'new_buyers', n.get_int_value()),
            "newContacts": lambda n : setattr(self, 'new_contacts', n.get_int_value()),
            "orders": lambda n : setattr(self, 'orders', n.get_int_value()),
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
        writer.write_object_value("clicks", self.clicks)
        writer.write_object_value("impressions", self.impressions)
        writer.write_int_value("newBuyers", self.new_buyers)
        writer.write_int_value("newContacts", self.new_contacts)
        writer.write_int_value("orders", self.orders)
        writer.write_str_value("revenue", self.revenue)
        writer.write_collection_of_object_values("spend", self.spend)
        writer.write_additional_data_value(self.additional_data)
    

