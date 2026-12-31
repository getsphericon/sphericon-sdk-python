from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .email_address import EmailAddress
    from .entity_id import EntityId
    from .split_test_hours import SplitTestHours
    from .split_test_share import SplitTestShare
    from .update_email_broadcast_variant_input import UpdateEmailBroadcastVariantInput
    from .winner_metric import WinnerMetric

@dataclass
class UpdateEmailBroadcastInput(BackedModel, Parsable):
    """
    Request body for updating a draft email broadcast
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Sender email address: a new value must be on a verified Sending domain of the workspace, or the write is a 400. An unchanged one is not re-checked, so a draft whose domain lost verification stays editable. Null goes back to the integration's default, omitted keeps it.
    from_email: Optional[EmailAddress] = None
    # Sending integration, of the broadcast's Channel; null means the Channel's default. A change to an archived integration, or to one of another Channel, is refused with 400; the stored one written again is kept.
    integration_id: Optional[EntityId] = None
    # Internal broadcast name
    name: Optional[str] = None
    # The segment the broadcast goes to. A change to an archived segment is refused with 400; the stored one written again is kept, archived or not.
    segment_id: Optional[str] = None
    # Test hours; default 4, 24 on revenue
    test_duration: Optional[SplitTestHours] = None
    # Test share %, default 20
    test_share: Optional[SplitTestShare] = None
    # The topic the broadcast belongs to (ADR 0276), chosen while it is a draft; null removes it, omitted keeps it. An unknown or archived topic is refused with 400; the stored one written again is kept.
    topic_id: Optional[EntityId] = None
    # Its content: one Variant, or up to 8 to split test; an omitted field of it keeps its value. Omitted keeps the content.
    variants: Optional[list[UpdateEmailBroadcastVariantInput]] = None
    # Default click_rate
    winner_metric: Optional[WinnerMetric] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateEmailBroadcastInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateEmailBroadcastInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateEmailBroadcastInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .email_address import EmailAddress
        from .entity_id import EntityId
        from .split_test_hours import SplitTestHours
        from .split_test_share import SplitTestShare
        from .update_email_broadcast_variant_input import UpdateEmailBroadcastVariantInput
        from .winner_metric import WinnerMetric

        from .email_address import EmailAddress
        from .entity_id import EntityId
        from .split_test_hours import SplitTestHours
        from .split_test_share import SplitTestShare
        from .update_email_broadcast_variant_input import UpdateEmailBroadcastVariantInput
        from .winner_metric import WinnerMetric

        fields: dict[str, Callable[[Any], None]] = {
            "fromEmail": lambda n : setattr(self, 'from_email', n.get_object_value(EmailAddress)),
            "integrationId": lambda n : setattr(self, 'integration_id', n.get_object_value(EntityId)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "segmentId": lambda n : setattr(self, 'segment_id', n.get_str_value()),
            "testDuration": lambda n : setattr(self, 'test_duration', n.get_object_value(SplitTestHours)),
            "testShare": lambda n : setattr(self, 'test_share', n.get_object_value(SplitTestShare)),
            "topicId": lambda n : setattr(self, 'topic_id', n.get_object_value(EntityId)),
            "variants": lambda n : setattr(self, 'variants', n.get_collection_of_object_values(UpdateEmailBroadcastVariantInput)),
            "winnerMetric": lambda n : setattr(self, 'winner_metric', n.get_enum_value(WinnerMetric)),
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
        writer.write_object_value("fromEmail", self.from_email)
        writer.write_object_value("integrationId", self.integration_id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("segmentId", self.segment_id)
        writer.write_object_value("testDuration", self.test_duration)
        writer.write_object_value("testShare", self.test_share)
        writer.write_object_value("topicId", self.topic_id)
        writer.write_collection_of_object_values("variants", self.variants)
        writer.write_enum_value("winnerMetric", self.winner_metric)
    

