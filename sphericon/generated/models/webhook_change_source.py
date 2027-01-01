from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity_id import EntityId

@dataclass
class WebhookChangeSource(AdditionalDataHolder, BackedModel, Parsable):
    """
    What made the change a delivery tells of: whose request, page or message published the event. An event published later in answer to a change, by a Rule, an Automation or a background job, says `system` and not the source of the change it answers. A User or a staff member is never identified here.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The API token of an `api_token` change, by its id: a receiver that writes with the token knows its own changes by it. Null for every other kind
    api_token_id: Optional[EntityId] = None
    # The kind, an open enum (ADR 0345): `WebhookChangeSourceKind` lists the kinds known today, and a later release may add one, so a receiver accepts a string it does not know. `contact`: the person themselves, known or not, by a page, a link, a form or a message to a bot. `user`: a User signed in to the app. `api_token`: a request with an API token of the Workspace. `organization_token`: a request with an Organization token. `personal_token`: a request with a Personal token. `agent_connection`: a request through an Agent connection. `staff`: the platform's own staff. `system`: the app (a Rule, an Automation, a background job), or a provider or another connected service that reported it.
    kind: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WebhookChangeSource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WebhookChangeSource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WebhookChangeSource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId

        from .entity_id import EntityId

        fields: dict[str, Callable[[Any], None]] = {
            "apiTokenId": lambda n : setattr(self, 'api_token_id', n.get_object_value(EntityId)),
            "kind": lambda n : setattr(self, 'kind', n.get_str_value()),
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
        writer.write_object_value("apiTokenId", self.api_token_id)
        writer.write_str_value("kind", self.kind)
        writer.write_additional_data_value(self.additional_data)
    

