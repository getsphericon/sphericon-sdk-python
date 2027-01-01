from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_overlap import AdSpendOverlap
    from .ad_spend_reading_state import AdSpendReadingState
    from .sync_run_error_code import SyncRunErrorCode
    from .timestamp import Timestamp

@dataclass
class AdSpendReadingSettings(AdditionalDataHolder, BackedModel, Parsable):
    """
    The reading of a Connection's ad spend that is turned on.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Why the last read failed; null once one succeeds.
    error: Optional[SyncRunErrorCode] = None
    # When a period was last read whole; null before the first.
    last_read_at: Optional[Timestamp] = None
    # When the next read or try is due; null while the reading waits or is paused.
    next_read_at: Optional[Timestamp] = None
    # While the reading waits for a choice, the first places without one that it met.
    overlap: Optional[list[AdSpendOverlap]] = None
    # Where it stands.
    state: Optional[AdSpendReadingState] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendReadingSettings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendReadingSettings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendReadingSettings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_overlap import AdSpendOverlap
        from .ad_spend_reading_state import AdSpendReadingState
        from .sync_run_error_code import SyncRunErrorCode
        from .timestamp import Timestamp

        from .ad_spend_overlap import AdSpendOverlap
        from .ad_spend_reading_state import AdSpendReadingState
        from .sync_run_error_code import SyncRunErrorCode
        from .timestamp import Timestamp

        fields: dict[str, Callable[[Any], None]] = {
            "error": lambda n : setattr(self, 'error', n.get_enum_value(SyncRunErrorCode)),
            "lastReadAt": lambda n : setattr(self, 'last_read_at', n.get_object_value(Timestamp)),
            "nextReadAt": lambda n : setattr(self, 'next_read_at', n.get_object_value(Timestamp)),
            "overlap": lambda n : setattr(self, 'overlap', n.get_collection_of_object_values(AdSpendOverlap)),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(AdSpendReadingState)),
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
        writer.write_enum_value("error", self.error)
        writer.write_object_value("lastReadAt", self.last_read_at)
        writer.write_object_value("nextReadAt", self.next_read_at)
        writer.write_collection_of_object_values("overlap", self.overlap)
        writer.write_enum_value("state", self.state)
        writer.write_additional_data_value(self.additional_data)
    

