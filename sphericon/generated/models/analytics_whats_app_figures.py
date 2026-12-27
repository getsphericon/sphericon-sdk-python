from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytics_click_cohort import AnalyticsClickCohort
    from .analytics_surfaces import AnalyticsSurfaces

@dataclass
class AnalyticsWhatsAppFigures(AdditionalDataHolder, BackedModel, Parsable):
    """
    WhatsApp over some Report days. A read is no open.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The messages a rate is counted over: the Broadcast and Automation messages with Engagement tracking
    cohort: Optional[AnalyticsClickCohort] = None
    # Of the messages sent, those delivered, a read one with no delivery report among them
    delivered: Optional[int] = None
    # Messages that failed to send, of the day their send was taken up
    failed: Optional[int] = None
    # The first Report day, `YYYY-MM-DD`
    from_: Optional[str] = None
    # Of the messages sent, those read; read receipts can be off, so the rest are not known unread
    read: Optional[int] = None
    # Messages received from people on those days
    received: Optional[int] = None
    # Messages sent
    sent: Optional[int] = None
    # Messages skipped at send time, of the day their send was taken up
    skipped: Optional[int] = None
    # Times a person confirmed a subscription to the Channel, or on Telegram started the bot again. A Contact added without a confirmation and a return to email are not counted here, and are in `reachable`.
    subscribed: Optional[int] = None
    # `sent` by what asked for it
    surfaces: Optional[AnalyticsSurfaces] = None
    # The last Report day, included
    to: Optional[str] = None
    # Messages handed to the provider whose answer never came: in no other figure, never sent again
    unconfirmed: Optional[int] = None
    # Of the messages sent, those reported undelivered
    undelivered: Optional[int] = None
    # Undelivered ÷ sent (0–1)
    undelivered_rate: Optional[float] = None
    # Times a person unsubscribed on the Channel
    unsubscribed: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AnalyticsWhatsAppFigures:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AnalyticsWhatsAppFigures
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AnalyticsWhatsAppFigures()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytics_click_cohort import AnalyticsClickCohort
        from .analytics_surfaces import AnalyticsSurfaces

        from .analytics_click_cohort import AnalyticsClickCohort
        from .analytics_surfaces import AnalyticsSurfaces

        fields: dict[str, Callable[[Any], None]] = {
            "cohort": lambda n : setattr(self, 'cohort', n.get_object_value(AnalyticsClickCohort)),
            "delivered": lambda n : setattr(self, 'delivered', n.get_int_value()),
            "failed": lambda n : setattr(self, 'failed', n.get_int_value()),
            "from": lambda n : setattr(self, 'from_', n.get_str_value()),
            "read": lambda n : setattr(self, 'read', n.get_int_value()),
            "received": lambda n : setattr(self, 'received', n.get_int_value()),
            "sent": lambda n : setattr(self, 'sent', n.get_int_value()),
            "skipped": lambda n : setattr(self, 'skipped', n.get_int_value()),
            "subscribed": lambda n : setattr(self, 'subscribed', n.get_int_value()),
            "surfaces": lambda n : setattr(self, 'surfaces', n.get_object_value(AnalyticsSurfaces)),
            "to": lambda n : setattr(self, 'to', n.get_str_value()),
            "unconfirmed": lambda n : setattr(self, 'unconfirmed', n.get_int_value()),
            "undelivered": lambda n : setattr(self, 'undelivered', n.get_int_value()),
            "undeliveredRate": lambda n : setattr(self, 'undelivered_rate', n.get_float_value()),
            "unsubscribed": lambda n : setattr(self, 'unsubscribed', n.get_int_value()),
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
        writer.write_object_value("cohort", self.cohort)
        writer.write_int_value("delivered", self.delivered)
        writer.write_int_value("failed", self.failed)
        writer.write_str_value("from", self.from_)
        writer.write_int_value("read", self.read)
        writer.write_int_value("received", self.received)
        writer.write_int_value("sent", self.sent)
        writer.write_int_value("skipped", self.skipped)
        writer.write_int_value("subscribed", self.subscribed)
        writer.write_object_value("surfaces", self.surfaces)
        writer.write_str_value("to", self.to)
        writer.write_int_value("unconfirmed", self.unconfirmed)
        writer.write_int_value("undelivered", self.undelivered)
        writer.write_float_value("undeliveredRate", self.undelivered_rate)
        writer.write_int_value("unsubscribed", self.unsubscribed)
        writer.write_additional_data_value(self.additional_data)
    

