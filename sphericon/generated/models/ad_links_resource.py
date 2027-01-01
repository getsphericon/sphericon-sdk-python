from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_link import AdLink
    from .analytics_days import AnalyticsDays
    from .timestamp import Timestamp
    from .untagged_paid_visits import UntaggedPaidVisits

@dataclass
class AdLinksResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    The link suffixes of the ad platforms, and whether visits tagged by them arrive
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # When the last visit of the period with a `utm_id` came; null when none did
    last_tagged_at: Optional[Timestamp] = None
    # The links property
    links: Optional[list[AdLink]] = None
    # The Report days the arrivals are read over: the last 30
    period: Optional[AnalyticsDays] = None
    # The largest groups of them, 20 at most
    untagged: Optional[list[UntaggedPaidVisits]] = None
    # The paid visits of the period that came without a `utm_id`
    untagged_visits: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdLinksResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdLinksResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdLinksResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_link import AdLink
        from .analytics_days import AnalyticsDays
        from .timestamp import Timestamp
        from .untagged_paid_visits import UntaggedPaidVisits

        from .ad_link import AdLink
        from .analytics_days import AnalyticsDays
        from .timestamp import Timestamp
        from .untagged_paid_visits import UntaggedPaidVisits

        fields: dict[str, Callable[[Any], None]] = {
            "lastTaggedAt": lambda n : setattr(self, 'last_tagged_at', n.get_object_value(Timestamp)),
            "links": lambda n : setattr(self, 'links', n.get_collection_of_object_values(AdLink)),
            "period": lambda n : setattr(self, 'period', n.get_object_value(AnalyticsDays)),
            "untagged": lambda n : setattr(self, 'untagged', n.get_collection_of_object_values(UntaggedPaidVisits)),
            "untaggedVisits": lambda n : setattr(self, 'untagged_visits', n.get_int_value()),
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
        writer.write_object_value("lastTaggedAt", self.last_tagged_at)
        writer.write_collection_of_object_values("links", self.links)
        writer.write_object_value("period", self.period)
        writer.write_collection_of_object_values("untagged", self.untagged)
        writer.write_int_value("untaggedVisits", self.untagged_visits)
        writer.write_additional_data_value(self.additional_data)
    

