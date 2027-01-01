from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_reading_settings import AdSpendReadingSettings

@dataclass
class AdSpendReading(AdditionalDataHolder, BackedModel, Parsable):
    """
    The reading of a Connection's ad spend.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Null while it is not turned on.
    reading: Optional[AdSpendReadingSettings] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendReading:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendReading
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendReading()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_reading_settings import AdSpendReadingSettings

        from .ad_spend_reading_settings import AdSpendReadingSettings

        fields: dict[str, Callable[[Any], None]] = {
            "reading": lambda n : setattr(self, 'reading', n.get_object_value(AdSpendReadingSettings)),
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
        writer.write_object_value("reading", self.reading)
        writer.write_additional_data_value(self.additional_data)
    

