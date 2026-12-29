from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_api_token_response import CreateApiTokenResponse
    from .timestamp import Timestamp

@dataclass
class CreatedOrganizationWorkspace(AdditionalDataHolder, BackedModel, Parsable):
    """
    The new Workspace, with the API token that was asked for
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The API token of the new Workspace with its secret, shown once; null when none was asked for
    api_token: Optional[CreateApiTokenResponse] = None
    # When the Workspace was created
    created_at: Optional[datetime.datetime] = None
    # When it was deleted; null while it is live
    discarded_at: Optional[Timestamp] = None
    # When the data of a deleted Workspace will be erased; null while it is live
    erase_at: Optional[Timestamp] = None
    # The Workspace id
    id: Optional[str] = None
    # The Workspace's name
    name: Optional[str] = None
    # The revision of the Workspace this answer shows (ADR 0119): a rename names it in `If-Match`
    revision: Optional[int] = None
    # When it was suspended; null while it is not
    suspended_at: Optional[Timestamp] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreatedOrganizationWorkspace:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreatedOrganizationWorkspace
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreatedOrganizationWorkspace()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_api_token_response import CreateApiTokenResponse
        from .timestamp import Timestamp

        from .create_api_token_response import CreateApiTokenResponse
        from .timestamp import Timestamp

        fields: dict[str, Callable[[Any], None]] = {
            "apiToken": lambda n : setattr(self, 'api_token', n.get_object_value(CreateApiTokenResponse)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "discardedAt": lambda n : setattr(self, 'discarded_at', n.get_object_value(Timestamp)),
            "eraseAt": lambda n : setattr(self, 'erase_at', n.get_object_value(Timestamp)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "revision": lambda n : setattr(self, 'revision', n.get_int_value()),
            "suspendedAt": lambda n : setattr(self, 'suspended_at', n.get_object_value(Timestamp)),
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
        writer.write_object_value("apiToken", self.api_token)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_object_value("discardedAt", self.discarded_at)
        writer.write_object_value("eraseAt", self.erase_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_int_value("revision", self.revision)
        writer.write_object_value("suspendedAt", self.suspended_at)
        writer.write_additional_data_value(self.additional_data)
    

