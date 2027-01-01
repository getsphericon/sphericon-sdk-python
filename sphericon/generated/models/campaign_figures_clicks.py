from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .campaign_figures_clicks_member1 import CampaignFigures_clicksMember1

@dataclass
class CampaignFigures_clicks(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes CampaignFigures_clicksMember1, int
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type CampaignFigures_clicksMember1
    campaign_figures_clicks_member1: Optional[CampaignFigures_clicksMember1] = None
    # Composed type representation for type int
    int64: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignFigures_clicks:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignFigures_clicks
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = CampaignFigures_clicks()
        if int64_value := parse_node.get_int_value():
            result.int64 = int64_value
        else:
            from .campaign_figures_clicks_member1 import CampaignFigures_clicksMember1

            result.campaign_figures_clicks_member1 = CampaignFigures_clicksMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_figures_clicks_member1 import CampaignFigures_clicksMember1

        if self.campaign_figures_clicks_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.campaign_figures_clicks_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.int64:
            writer.write_int_value(None, self.int64)
        else:
            writer.write_object_value(None, self.campaign_figures_clicks_member1)
    

