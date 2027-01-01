from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytics_days import AnalyticsDays
    from .campaign_figures import CampaignFigures
    from .campaign_orders_in_currency import CampaignOrdersInCurrency
    from .campaign_row import CampaignRow
    from .currency_code import CurrencyCode

@dataclass
class CampaignReport(AdditionalDataHolder, BackedModel, Parsable):
    """
    What each campaign cost and brought. The two rows of no campaign come first, when anythingcame to them, then the campaigns, the most spent first
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # How many days before an Order its source may be
    ad_window_days: Optional[int] = None
    # False when the visits of the period, or its leads, name more than 10,000 campaigns: only the most visited ofthem have a row then, and no campaign is told to have no visits
    all_visits_read: Optional[bool] = None
    # The items of the page, in the order of the list
    items: Optional[list[CampaignRow]] = None
    # Orders placed in the period in another currency, in no figure
    other_currency_orders: Optional[list[CampaignOrdersInCurrency]] = None
    # How many campaigns have an `overlap`
    overlapping_campaigns: Optional[int] = None
    # The period asked for
    period: Optional[AnalyticsDays] = None
    # The currency of every `revenue`; null until the first Order or an owner or admin sets it
    reporting_currency: Optional[CurrencyCode] = None
    # The rows of every page together, each Order once
    total: Optional[CampaignFigures] = None
    # How many items the whole list holds, whatever the page
    total_items: Optional[int] = None
    # How many pages the list holds at this `pageSize`; 0 for an empty list
    total_pages: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignReport:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignReport
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignReport()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytics_days import AnalyticsDays
        from .campaign_figures import CampaignFigures
        from .campaign_orders_in_currency import CampaignOrdersInCurrency
        from .campaign_row import CampaignRow
        from .currency_code import CurrencyCode

        from .analytics_days import AnalyticsDays
        from .campaign_figures import CampaignFigures
        from .campaign_orders_in_currency import CampaignOrdersInCurrency
        from .campaign_row import CampaignRow
        from .currency_code import CurrencyCode

        fields: dict[str, Callable[[Any], None]] = {
            "adWindowDays": lambda n : setattr(self, 'ad_window_days', n.get_int_value()),
            "allVisitsRead": lambda n : setattr(self, 'all_visits_read', n.get_bool_value()),
            "items": lambda n : setattr(self, 'items', n.get_collection_of_object_values(CampaignRow)),
            "otherCurrencyOrders": lambda n : setattr(self, 'other_currency_orders', n.get_collection_of_object_values(CampaignOrdersInCurrency)),
            "overlappingCampaigns": lambda n : setattr(self, 'overlapping_campaigns', n.get_int_value()),
            "period": lambda n : setattr(self, 'period', n.get_object_value(AnalyticsDays)),
            "reportingCurrency": lambda n : setattr(self, 'reporting_currency', n.get_object_value(CurrencyCode)),
            "total": lambda n : setattr(self, 'total', n.get_object_value(CampaignFigures)),
            "totalItems": lambda n : setattr(self, 'total_items', n.get_int_value()),
            "totalPages": lambda n : setattr(self, 'total_pages', n.get_int_value()),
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
        writer.write_int_value("adWindowDays", self.ad_window_days)
        writer.write_bool_value("allVisitsRead", self.all_visits_read)
        writer.write_collection_of_object_values("items", self.items)
        writer.write_collection_of_object_values("otherCurrencyOrders", self.other_currency_orders)
        writer.write_int_value("overlappingCampaigns", self.overlapping_campaigns)
        writer.write_object_value("period", self.period)
        writer.write_object_value("reportingCurrency", self.reporting_currency)
        writer.write_object_value("total", self.total)
        writer.write_int_value("totalItems", self.total_items)
        writer.write_int_value("totalPages", self.total_pages)
        writer.write_additional_data_value(self.additional_data)
    

