from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .connection_check_issue import ConnectionCheckIssue
    from .connection_check_state import ConnectionCheckState
    from .connection_sender_check_per_day import ConnectionSenderCheck_perDay
    from .connection_sender_check_per_second import ConnectionSenderCheck_perSecond

@dataclass
class ConnectionSenderCheck(AdditionalDataHolder, BackedModel, Parsable):
    """
    What a check found of one sender of the account
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Whether the sender can send: `unavailable` for a number that is not connected, or one the Provider refuses
    availability: Optional[ConnectionCheckState] = None
    # An id: a decimal string
    integration_id: Optional[str] = None
    # Why it cannot, when the Provider says
    issue: Optional[ConnectionCheckIssue] = None
    # The Integration's name
    name: Optional[str] = None
    # The recipients a day the Provider allows the account this sender belongs to; null when it reports none
    per_day: Optional[ConnectionSenderCheck_perDay] = None
    # The messages a second the Provider takes through this sender; null when it reports none
    per_second: Optional[ConnectionSenderCheck_perSecond] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConnectionSenderCheck:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConnectionSenderCheck
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConnectionSenderCheck()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .connection_check_issue import ConnectionCheckIssue
        from .connection_check_state import ConnectionCheckState
        from .connection_sender_check_per_day import ConnectionSenderCheck_perDay
        from .connection_sender_check_per_second import ConnectionSenderCheck_perSecond

        from .connection_check_issue import ConnectionCheckIssue
        from .connection_check_state import ConnectionCheckState
        from .connection_sender_check_per_day import ConnectionSenderCheck_perDay
        from .connection_sender_check_per_second import ConnectionSenderCheck_perSecond

        fields: dict[str, Callable[[Any], None]] = {
            "availability": lambda n : setattr(self, 'availability', n.get_enum_value(ConnectionCheckState)),
            "integrationId": lambda n : setattr(self, 'integration_id', n.get_str_value()),
            "issue": lambda n : setattr(self, 'issue', n.get_enum_value(ConnectionCheckIssue)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "perDay": lambda n : setattr(self, 'per_day', n.get_object_value(ConnectionSenderCheck_perDay)),
            "perSecond": lambda n : setattr(self, 'per_second', n.get_object_value(ConnectionSenderCheck_perSecond)),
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
        writer.write_enum_value("availability", self.availability)
        writer.write_str_value("integrationId", self.integration_id)
        writer.write_enum_value("issue", self.issue)
        writer.write_str_value("name", self.name)
        writer.write_object_value("perDay", self.per_day)
        writer.write_object_value("perSecond", self.per_second)
        writer.write_additional_data_value(self.additional_data)
    

