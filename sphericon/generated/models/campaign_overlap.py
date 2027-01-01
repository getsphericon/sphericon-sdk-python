from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_origin import AdSpendOrigin
    from .analytics_days import AnalyticsDays

@dataclass
class CampaignOverlap(AdditionalDataHolder, BackedModel, Parsable):
    """
    The days more than one origin holds spend of a campaign for, which is added up
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Runs of days without a gap
    days: Optional[list[AnalyticsDays]] = None
    # The origins property
    origins: Optional[list[AdSpendOrigin]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignOverlap:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignOverlap
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignOverlap()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_origin import AdSpendOrigin
        from .analytics_days import AnalyticsDays

        from .ad_spend_origin import AdSpendOrigin
        from .analytics_days import AnalyticsDays

        fields: dict[str, Callable[[Any], None]] = {
            "days": lambda n : setattr(self, 'days', n.get_collection_of_object_values(AnalyticsDays)),
            "origins": lambda n : setattr(self, 'origins', n.get_collection_of_enum_values(AdSpendOrigin)),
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
        writer.write_collection_of_object_values("days", self.days)
        writer.write_collection_of_enum_values("origins", self.origins)
        writer.write_additional_data_value(self.additional_data)
    

