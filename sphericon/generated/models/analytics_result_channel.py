from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytics_result_channel_name import AnalyticsResultChannelName
    from .workspace_result_figure import WorkspaceResultFigure

@dataclass
class AnalyticsResultChannel(AdditionalDataHolder, BackedModel, Parsable):
    """
    What one Channel's messages led to. The count is by the day of the Event, the rate is of thetracked messages sent on those days, whenever the Event came: do not divide one by the other.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # A Channel a Result's figures are split by
    channel: Optional[AnalyticsResultChannelName] = None
    # A report's figure of one Result over its messages (ADR 0404)
    current: Optional[WorkspaceResultFigure] = None
    # A report's figure of one Result over its messages (ADR 0404)
    previous: Optional[WorkspaceResultFigure] = None
    # The previousTracked property
    previous_tracked: Optional[int] = None
    # Tracked messages sent in the period: the rate's denominator
    tracked: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AnalyticsResultChannel:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AnalyticsResultChannel
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AnalyticsResultChannel()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytics_result_channel_name import AnalyticsResultChannelName
        from .workspace_result_figure import WorkspaceResultFigure

        from .analytics_result_channel_name import AnalyticsResultChannelName
        from .workspace_result_figure import WorkspaceResultFigure

        fields: dict[str, Callable[[Any], None]] = {
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(AnalyticsResultChannelName)),
            "current": lambda n : setattr(self, 'current', n.get_object_value(WorkspaceResultFigure)),
            "previous": lambda n : setattr(self, 'previous', n.get_object_value(WorkspaceResultFigure)),
            "previousTracked": lambda n : setattr(self, 'previous_tracked', n.get_int_value()),
            "tracked": lambda n : setattr(self, 'tracked', n.get_int_value()),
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
        writer.write_enum_value("channel", self.channel)
        writer.write_object_value("current", self.current)
        writer.write_object_value("previous", self.previous)
        writer.write_int_value("previousTracked", self.previous_tracked)
        writer.write_int_value("tracked", self.tracked)
        writer.write_additional_data_value(self.additional_data)
    

