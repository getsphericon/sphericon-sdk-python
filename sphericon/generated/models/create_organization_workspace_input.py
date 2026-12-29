from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_api_token_input import CreateApiTokenInput

@dataclass
class CreateOrganizationWorkspaceInput(BackedModel, Parsable):
    """
    A Workspace to create in the Organization
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # One API token of the new Workspace, returned in this answer alone. It may hold any scope but`mcp:persistent_approval`. No operation makes a token for a Workspace that exists
    api_token: Optional[CreateApiTokenInput] = None
    # The Workspace's name
    name: Optional[str] = None
    # The Organization Owner who becomes its Owner. Without one it is the person who made the token,while they are an Organization Owner, and otherwise the oldest Organization Owner
    owner_email: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateOrganizationWorkspaceInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateOrganizationWorkspaceInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateOrganizationWorkspaceInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_api_token_input import CreateApiTokenInput

        from .create_api_token_input import CreateApiTokenInput

        fields: dict[str, Callable[[Any], None]] = {
            "apiToken": lambda n : setattr(self, 'api_token', n.get_object_value(CreateApiTokenInput)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "ownerEmail": lambda n : setattr(self, 'owner_email', n.get_str_value()),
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
        writer.write_str_value("name", self.name)
        writer.write_str_value("ownerEmail", self.owner_email)
    

