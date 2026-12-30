from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .webhook_event_selection_input import WebhookEventSelectionInput

@dataclass
class UpdateWebhookInput(BackedModel, Parsable):
    """
    Request body for updating a webhook endpoint
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Whether the endpoint receives deliveries. Those queued before it is turned off wait, and go out once it is turned on, the oldest first, unless they are more than 72 hours old. Events that happen while it is off are not sent later.
    enabled: Optional[bool] = None
    # Event selections. An empty filter receives all ordinary live Workspace Events. Operational Events always require explicit selection.
    event_types: Optional[list[WebhookEventSelectionInput]] = None
    # The API tokens whose changes the endpoint leaves out, by id: an Event a request with one of them publishes is not sent here, whatever the Event selections. What the app does later in answer, such as an Action of a Rule or a Step of an Automation, and what a background job finishes is sent. What the change does at once is part of it: an Enrollment that an opt-out ends is not sent. The list replaces the current one, and an empty list leaves nothing out. A token added is an API token of this Workspace that is not revoked: not a Personal token, an Agent connection or an Organization token. A revoked one already in the list may stay.
    excluded_api_token_ids: Optional[list[str]] = None
    # Destination URL (absolute http or https)
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateWebhookInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateWebhookInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateWebhookInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .webhook_event_selection_input import WebhookEventSelectionInput

        from .webhook_event_selection_input import WebhookEventSelectionInput

        fields: dict[str, Callable[[Any], None]] = {
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "eventTypes": lambda n : setattr(self, 'event_types', n.get_collection_of_object_values(WebhookEventSelectionInput)),
            "excludedApiTokenIds": lambda n : setattr(self, 'excluded_api_token_ids', n.get_collection_of_primitive_values(str)),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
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
        writer.write_bool_value("enabled", self.enabled)
        writer.write_collection_of_object_values("eventTypes", self.event_types)
        writer.write_collection_of_primitive_values("excludedApiTokenIds", self.excluded_api_token_ids)
        writer.write_str_value("url", self.url)
    

