from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_overlap_choice import AdSpendOverlapChoice
    from .ad_spend_place import AdSpendPlace

@dataclass
class SettleAdSpendOverlapInput(BackedModel, Parsable):
    """
    Request body for settling an overlap of ad spend.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # What becomes of the given spend.
    choice: Optional[AdSpendOverlapChoice] = None
    # Every place of `overlap` as you read it, in any order.
    places: Optional[list[AdSpendPlace]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SettleAdSpendOverlapInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SettleAdSpendOverlapInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SettleAdSpendOverlapInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_overlap_choice import AdSpendOverlapChoice
        from .ad_spend_place import AdSpendPlace

        from .ad_spend_overlap_choice import AdSpendOverlapChoice
        from .ad_spend_place import AdSpendPlace

        fields: dict[str, Callable[[Any], None]] = {
            "choice": lambda n : setattr(self, 'choice', n.get_enum_value(AdSpendOverlapChoice)),
            "places": lambda n : setattr(self, 'places', n.get_collection_of_object_values(AdSpendPlace)),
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
        writer.write_enum_value("choice", self.choice)
        writer.write_collection_of_object_values("places", self.places)
    

