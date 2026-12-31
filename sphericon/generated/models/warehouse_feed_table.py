from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .sync_run_error_code import SyncRunErrorCode
    from .timestamp import Timestamp
    from .warehouse_feed_load_state import WarehouseFeedLoadState
    from .warehouse_feed_start_over_reason import WarehouseFeedStartOverReason
    from .warehouse_feed_table_name import WarehouseFeedTableName

@dataclass
class WarehouseFeedTable(AdditionalDataHolder, BackedModel, Parsable):
    """
    One table of a Warehouse feed. Each is loaded on its own, so one that fails does not stop the others.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Why the last load failed; null once one succeeds. It is tried again after a pause that grows with the failures in a row, up to the interval of the feed.
    error: Optional[SyncRunErrorCode] = None
    # The table has everything written up to this time; null until the first load ends.
    last_loaded_at: Optional[Timestamp] = None
    # A table of a Warehouse feed, by the name it has in the customer's database.
    name: Optional[WarehouseFeedTableName] = None
    # When the load of the interval goes on or the next one starts, or a failed one is tried again; null for a table that stopped. A load asked for does not move it.
    next_load_at: Optional[Timestamp] = None
    # Why everything is loaded again; null unless the state is `again`.
    start_over_reason: Optional[WarehouseFeedStartOverReason] = None
    # How far a table has come: `first` until the whole history is in it, then `following`. `again` while everything is loaded into a new table that then takes the place of this one: until then this one stays as it was, or is absent if it was dropped.
    state: Optional[WarehouseFeedLoadState] = None
    # When the loads stopped at a failure no other try mends, such as a refused password or a missing right; null while they go on. They go on once the Connection is authorized again.
    stopped_at: Optional[Timestamp] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WarehouseFeedTable:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WarehouseFeedTable
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WarehouseFeedTable()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .sync_run_error_code import SyncRunErrorCode
        from .timestamp import Timestamp
        from .warehouse_feed_load_state import WarehouseFeedLoadState
        from .warehouse_feed_start_over_reason import WarehouseFeedStartOverReason
        from .warehouse_feed_table_name import WarehouseFeedTableName

        from .sync_run_error_code import SyncRunErrorCode
        from .timestamp import Timestamp
        from .warehouse_feed_load_state import WarehouseFeedLoadState
        from .warehouse_feed_start_over_reason import WarehouseFeedStartOverReason
        from .warehouse_feed_table_name import WarehouseFeedTableName

        fields: dict[str, Callable[[Any], None]] = {
            "error": lambda n : setattr(self, 'error', n.get_enum_value(SyncRunErrorCode)),
            "lastLoadedAt": lambda n : setattr(self, 'last_loaded_at', n.get_object_value(Timestamp)),
            "name": lambda n : setattr(self, 'name', n.get_enum_value(WarehouseFeedTableName)),
            "nextLoadAt": lambda n : setattr(self, 'next_load_at', n.get_object_value(Timestamp)),
            "startOverReason": lambda n : setattr(self, 'start_over_reason', n.get_enum_value(WarehouseFeedStartOverReason)),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(WarehouseFeedLoadState)),
            "stoppedAt": lambda n : setattr(self, 'stopped_at', n.get_object_value(Timestamp)),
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
        writer.write_object_value("lastLoadedAt", self.last_loaded_at)
        writer.write_enum_value("name", self.name)
        writer.write_object_value("nextLoadAt", self.next_load_at)
        writer.write_enum_value("startOverReason", self.start_over_reason)
        writer.write_enum_value("state", self.state)
        writer.write_object_value("stoppedAt", self.stopped_at)
        writer.write_additional_data_value(self.additional_data)
    

