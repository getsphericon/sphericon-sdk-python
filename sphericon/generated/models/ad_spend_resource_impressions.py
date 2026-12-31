from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_resource_impressions_member1 import AdSpendResource_impressionsMember1

@dataclass
class AdSpendResource_impressions(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes AdSpendResource_impressionsMember1, int
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type AdSpendResource_impressionsMember1
    ad_spend_resource_impressions_member1: Optional[AdSpendResource_impressionsMember1] = None
    # Composed type representation for type int
    int64: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendResource_impressions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendResource_impressions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = AdSpendResource_impressions()
        if int64_value := parse_node.get_int_value():
            result.int64 = int64_value
        else:
            from .ad_spend_resource_impressions_member1 import AdSpendResource_impressionsMember1

            result.ad_spend_resource_impressions_member1 = AdSpendResource_impressionsMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_resource_impressions_member1 import AdSpendResource_impressionsMember1

        if self.ad_spend_resource_impressions_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.ad_spend_resource_impressions_member1)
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
            writer.write_object_value(None, self.ad_spend_resource_impressions_member1)
    

