from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .broadcast_schedule import BroadcastSchedule
    from .broadcast_send_state import BroadcastSendState
    from .email_address import EmailAddress
    from .email_broadcast_resource_channel import EmailBroadcastResource_channel
    from .email_broadcast_resource_test_duration import EmailBroadcastResource_testDuration
    from .email_broadcast_resource_test_share import EmailBroadcastResource_testShare
    from .email_broadcast_variant import EmailBroadcastVariant
    from .entity_id import EntityId
    from .timestamp import Timestamp
    from .version_number import VersionNumber
    from .winner_metric import WinnerMetric
    from .winner_verdict import WinnerVerdict

@dataclass
class EmailBroadcastResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    An email broadcast
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # When the broadcast was archived; null while it is kept. An archived broadcast is read-only until it is unarchived.
    archived_at: Optional[Timestamp] = None
    # The Channel the broadcast sends on, fixed when it was created
    channel: Optional[EmailBroadcastResource_channel] = None
    # Creation timestamp
    created_at: Optional[datetime.datetime] = None
    # When the broadcast failed
    failed_at: Optional[Timestamp] = None
    # Sender email address; null is the integration's default
    from_email: Optional[EmailAddress] = None
    # Unique identifier
    id: Optional[str] = None
    # Internal broadcast name
    name: Optional[str] = None
    # The revision of the state this answer shows (ADR 0119): an update, a change of its segment and Schedule name it
    revision: Optional[int] = None
    # When the broadcast is scheduled to send, or null while it is not scheduled
    schedule: Optional[BroadcastSchedule] = None
    # Segment this broadcast goes to; null while its audience is not chosen, which Schedule refuses (ADR 0149). All contacts is a segment whose condition is empty. Once the broadcast leaves draft it pins the segment's latest version (`segmentVersion`), which its recipients are resolved from.
    segment_id: Optional[EntityId] = None
    # The version of its segment the broadcast pinned when it was last scheduled or sent (ADR 0316): its recipients are resolved from that version's condition, so a later edit of the segment changes nothing for it. Null on a draft, which follows the segment's latest version; Unschedule and Cancel to draft drop the pin, and Schedule again, on a scheduled broadcast too, pins the then latest one
    segment_version: Optional[VersionNumber] = None
    # Where the broadcast is in its sending. Broadcasts created here are always drafts.
    send_state: Optional[BroadcastSendState] = None
    # When the broadcast finished sending
    sent_at: Optional[Timestamp] = None
    # How many hours the test window stays open; null for a broadcast that was never a Split test
    test_duration: Optional[EmailBroadcastResource_testDuration] = None
    # When the Split test's window ends: the test duration after the last message of the test share went out. Null until it did, and for a broadcast that is no Split test
    test_ends_at: Optional[Timestamp] = None
    # The percent of the audience that receives the test share; null for a broadcast that was never a Split test
    test_share: Optional[EmailBroadcastResource_testShare] = None
    # The topic the broadcast belongs to (ADR 0276); null for none. An opt-out of it stops the broadcast's email with an opt-out of all broadcasts, and the broadcast's unsubscribe link leaves the topic. It is chosen while the broadcast is a draft and fixed with its content.
    topic_id: Optional[EntityId] = None
    # Last update timestamp
    updated_at: Optional[datetime.datetime] = None
    # What the broadcast says: its Variants, each in the shape of its Channel (ADR 0152). One, or up to 8 for a Split test.
    variants: Optional[list[EmailBroadcastVariant]] = None
    # What the Split test's Winner is picked by; null for a broadcast that was never a Split test
    winner_metric: Optional[WinnerMetric] = None
    # The Variant picked as the Winner of the Split test; null while none is
    winner_variant_id: Optional[EntityId] = None
    # How it was picked, read once; null while no Winner is
    winner_verdict: Optional[WinnerVerdict] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EmailBroadcastResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EmailBroadcastResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EmailBroadcastResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .broadcast_schedule import BroadcastSchedule
        from .broadcast_send_state import BroadcastSendState
        from .email_address import EmailAddress
        from .email_broadcast_resource_channel import EmailBroadcastResource_channel
        from .email_broadcast_resource_test_duration import EmailBroadcastResource_testDuration
        from .email_broadcast_resource_test_share import EmailBroadcastResource_testShare
        from .email_broadcast_variant import EmailBroadcastVariant
        from .entity_id import EntityId
        from .timestamp import Timestamp
        from .version_number import VersionNumber
        from .winner_metric import WinnerMetric
        from .winner_verdict import WinnerVerdict

        from .broadcast_schedule import BroadcastSchedule
        from .broadcast_send_state import BroadcastSendState
        from .email_address import EmailAddress
        from .email_broadcast_resource_channel import EmailBroadcastResource_channel
        from .email_broadcast_resource_test_duration import EmailBroadcastResource_testDuration
        from .email_broadcast_resource_test_share import EmailBroadcastResource_testShare
        from .email_broadcast_variant import EmailBroadcastVariant
        from .entity_id import EntityId
        from .timestamp import Timestamp
        from .version_number import VersionNumber
        from .winner_metric import WinnerMetric
        from .winner_verdict import WinnerVerdict

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_object_value(Timestamp)),
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(EmailBroadcastResource_channel)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "failedAt": lambda n : setattr(self, 'failed_at', n.get_object_value(Timestamp)),
            "fromEmail": lambda n : setattr(self, 'from_email', n.get_object_value(EmailAddress)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "revision": lambda n : setattr(self, 'revision', n.get_int_value()),
            "schedule": lambda n : setattr(self, 'schedule', n.get_object_value(BroadcastSchedule)),
            "segmentId": lambda n : setattr(self, 'segment_id', n.get_object_value(EntityId)),
            "segmentVersion": lambda n : setattr(self, 'segment_version', n.get_object_value(VersionNumber)),
            "sendState": lambda n : setattr(self, 'send_state', n.get_enum_value(BroadcastSendState)),
            "sentAt": lambda n : setattr(self, 'sent_at', n.get_object_value(Timestamp)),
            "testDuration": lambda n : setattr(self, 'test_duration', n.get_object_value(EmailBroadcastResource_testDuration)),
            "testEndsAt": lambda n : setattr(self, 'test_ends_at', n.get_object_value(Timestamp)),
            "testShare": lambda n : setattr(self, 'test_share', n.get_object_value(EmailBroadcastResource_testShare)),
            "topicId": lambda n : setattr(self, 'topic_id', n.get_object_value(EntityId)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
            "variants": lambda n : setattr(self, 'variants', n.get_collection_of_object_values(EmailBroadcastVariant)),
            "winnerMetric": lambda n : setattr(self, 'winner_metric', n.get_enum_value(WinnerMetric)),
            "winnerVariantId": lambda n : setattr(self, 'winner_variant_id', n.get_object_value(EntityId)),
            "winnerVerdict": lambda n : setattr(self, 'winner_verdict', n.get_enum_value(WinnerVerdict)),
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
        writer.write_object_value("archivedAt", self.archived_at)
        writer.write_enum_value("channel", self.channel)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_object_value("failedAt", self.failed_at)
        writer.write_object_value("fromEmail", self.from_email)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_int_value("revision", self.revision)
        writer.write_object_value("schedule", self.schedule)
        writer.write_object_value("segmentId", self.segment_id)
        writer.write_object_value("segmentVersion", self.segment_version)
        writer.write_enum_value("sendState", self.send_state)
        writer.write_object_value("sentAt", self.sent_at)
        writer.write_object_value("testDuration", self.test_duration)
        writer.write_object_value("testEndsAt", self.test_ends_at)
        writer.write_object_value("testShare", self.test_share)
        writer.write_object_value("topicId", self.topic_id)
        writer.write_datetime_value("updatedAt", self.updated_at)
        writer.write_collection_of_object_values("variants", self.variants)
        writer.write_enum_value("winnerMetric", self.winner_metric)
        writer.write_object_value("winnerVariantId", self.winner_variant_id)
        writer.write_enum_value("winnerVerdict", self.winner_verdict)
        writer.write_additional_data_value(self.additional_data)
    

