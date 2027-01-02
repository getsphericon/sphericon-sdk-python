from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_spend_load_resource_loaded_by import AdSpendLoadResource_loadedBy

@dataclass
class AdSpendLoadResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    One load of a CSV file of ad spend, which a member made in the app. A row is of the load that gave itlast, also when the values were the same, so a later file takes over the rows it has in common with anearlier one
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # When the file was loaded
    created_at: Optional[datetime.datetime] = None
    # Unique identifier
    id: Optional[str] = None
    # The name of the member who loaded the file; null once they left the workspace
    loaded_by: Optional[AdSpendLoadResource_loadedBy] = None
    # How many of `rowsLeft` took the place of a row that was there before. An undo does not bring it back
    replaced_rows: Optional[int] = None
    # How many rows the file gave
    row_count: Optional[int] = None
    # How many rows are still of this load: what an undo deletes
    rows_left: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdSpendLoadResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdSpendLoadResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdSpendLoadResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_spend_load_resource_loaded_by import AdSpendLoadResource_loadedBy

        from .ad_spend_load_resource_loaded_by import AdSpendLoadResource_loadedBy

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "loadedBy": lambda n : setattr(self, 'loaded_by', n.get_object_value(AdSpendLoadResource_loadedBy)),
            "replacedRows": lambda n : setattr(self, 'replaced_rows', n.get_int_value()),
            "rowCount": lambda n : setattr(self, 'row_count', n.get_int_value()),
            "rowsLeft": lambda n : setattr(self, 'rows_left', n.get_int_value()),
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
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_object_value("loadedBy", self.loaded_by)
        writer.write_int_value("replacedRows", self.replaced_rows)
        writer.write_int_value("rowCount", self.row_count)
        writer.write_int_value("rowsLeft", self.rows_left)
        writer.write_additional_data_value(self.additional_data)
    

