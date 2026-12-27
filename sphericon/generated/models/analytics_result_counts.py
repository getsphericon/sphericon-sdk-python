from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class AnalyticsResultCounts(AdditionalDataHolder, BackedModel, Parsable):
    """
    The Events of one Result over some Report days: a count is by the day of the Event
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Those of them that followed a click of a message
    credited: Optional[int] = None
    # The first Report day, `YYYY-MM-DD`
    from_: Optional[str] = None
    # The last Report day, included
    to: Optional[str] = None
    # Events that matched the Result, credited to a message or not
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AnalyticsResultCounts:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AnalyticsResultCounts
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AnalyticsResultCounts()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "credited": lambda n : setattr(self, 'credited', n.get_int_value()),
            "from": lambda n : setattr(self, 'from_', n.get_str_value()),
            "to": lambda n : setattr(self, 'to', n.get_str_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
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
        writer.write_int_value("credited", self.credited)
        writer.write_str_value("from", self.from_)
        writer.write_str_value("to", self.to)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

