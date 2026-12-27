from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytics_result_channel import AnalyticsResultChannel
    from .analytics_result_counting import AnalyticsResult_counting
    from .analytics_result_counts import AnalyticsResultCounts

@dataclass
class AnalyticsResult(AdditionalDataHolder, BackedModel, Parsable):
    """
    One Result of the Workspace's list. A credit says which message was clicked before the Event,not that it caused it.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Their credited counts add up to `credited`
    channels: Optional[list[AnalyticsResultChannel]] = None
    # Share of the past credited, while partial
    counting: Optional[AnalyticsResult_counting] = None
    # The Events of one Result over some Report days: a count is by the day of the Event
    current: Optional[AnalyticsResultCounts] = None
    # Surrounding spaces are trimmed; a name empty then is refused (400)
    name: Optional[str] = None
    # The Events of one Result over some Report days: a count is by the day of the Event
    previous: Optional[AnalyticsResultCounts] = None
    # An id: a decimal string
    result_id: Optional[str] = None
    # The period by `interval`, oldest first; absent without `interval`
    series: Optional[list[AnalyticsResultCounts]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AnalyticsResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AnalyticsResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AnalyticsResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytics_result_channel import AnalyticsResultChannel
        from .analytics_result_counting import AnalyticsResult_counting
        from .analytics_result_counts import AnalyticsResultCounts

        from .analytics_result_channel import AnalyticsResultChannel
        from .analytics_result_counting import AnalyticsResult_counting
        from .analytics_result_counts import AnalyticsResultCounts

        fields: dict[str, Callable[[Any], None]] = {
            "channels": lambda n : setattr(self, 'channels', n.get_collection_of_object_values(AnalyticsResultChannel)),
            "counting": lambda n : setattr(self, 'counting', n.get_object_value(AnalyticsResult_counting)),
            "current": lambda n : setattr(self, 'current', n.get_object_value(AnalyticsResultCounts)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "previous": lambda n : setattr(self, 'previous', n.get_object_value(AnalyticsResultCounts)),
            "resultId": lambda n : setattr(self, 'result_id', n.get_str_value()),
            "series": lambda n : setattr(self, 'series', n.get_collection_of_object_values(AnalyticsResultCounts)),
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
        writer.write_collection_of_object_values("channels", self.channels)
        writer.write_object_value("counting", self.counting)
        writer.write_object_value("current", self.current)
        writer.write_str_value("name", self.name)
        writer.write_object_value("previous", self.previous)
        writer.write_str_value("resultId", self.result_id)
        writer.write_collection_of_object_values("series", self.series)
        writer.write_additional_data_value(self.additional_data)
    

