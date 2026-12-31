from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_input import AdSpendInput

@dataclass
class UpsertAdSpendInput(BackedModel, Parsable):
    """
    Request body for keeping ad spend in batch
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The rows to keep, at most 1000
    rows: Optional[list[AdSpendInput]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpsertAdSpendInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpsertAdSpendInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpsertAdSpendInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_input import AdSpendInput

        from .ad_spend_input import AdSpendInput

        fields: dict[str, Callable[[Any], None]] = {
            "rows": lambda n : setattr(self, 'rows', n.get_collection_of_object_values(AdSpendInput)),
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
        writer.write_collection_of_object_values("rows", self.rows)
    

