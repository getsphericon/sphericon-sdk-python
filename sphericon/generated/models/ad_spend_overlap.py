from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_origin import AdSpendOrigin
    from .ad_spend_overlap_account_id import AdSpendOverlap_accountId

@dataclass
class AdSpendOverlap(AdditionalDataHolder, BackedModel, Parsable):
    """
    A place that holds ad spend of the same campaigns and days.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The ad account; null for the rows of none.
    account_id: Optional[AdSpendOverlap_accountId] = None
    # The first campaigns, by name, or by id where there is none.
    campaigns: Optional[list[str]] = None
    # How many campaigns there are beyond those.
    more_campaigns: Optional[int] = None
    # Who gave it.
    origin: Optional[AdSpendOrigin] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendOverlap:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendOverlap
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendOverlap()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_origin import AdSpendOrigin
        from .ad_spend_overlap_account_id import AdSpendOverlap_accountId

        from .ad_spend_origin import AdSpendOrigin
        from .ad_spend_overlap_account_id import AdSpendOverlap_accountId

        fields: dict[str, Callable[[Any], None]] = {
            "accountId": lambda n : setattr(self, 'account_id', n.get_object_value(AdSpendOverlap_accountId)),
            "campaigns": lambda n : setattr(self, 'campaigns', n.get_collection_of_primitive_values(str)),
            "moreCampaigns": lambda n : setattr(self, 'more_campaigns', n.get_int_value()),
            "origin": lambda n : setattr(self, 'origin', n.get_enum_value(AdSpendOrigin)),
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
        writer.write_collection_of_primitive_values("campaigns", self.campaigns)
        writer.write_int_value("moreCampaigns", self.more_campaigns)
        writer.write_enum_value("origin", self.origin)
        writer.write_additional_data_value(self.additional_data)
    

