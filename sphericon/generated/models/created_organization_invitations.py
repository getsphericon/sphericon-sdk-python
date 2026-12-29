from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .organization_invitation_resource import OrganizationInvitationResource
    from .organization_skipped_invitation import OrganizationSkippedInvitation

@dataclass
class CreatedOrganizationInvitations(AdditionalDataHolder, BackedModel, Parsable):
    """
    What an invite came to: one Invitation for each address invited somewhere, and each Workspace anaddress was skipped for
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The invitations property
    invitations: Optional[list[OrganizationInvitationResource]] = None
    # The skipped property
    skipped: Optional[list[OrganizationSkippedInvitation]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreatedOrganizationInvitations:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreatedOrganizationInvitations
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreatedOrganizationInvitations()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .organization_invitation_resource import OrganizationInvitationResource
        from .organization_skipped_invitation import OrganizationSkippedInvitation

        from .organization_invitation_resource import OrganizationInvitationResource
        from .organization_skipped_invitation import OrganizationSkippedInvitation

        fields: dict[str, Callable[[Any], None]] = {
            "invitations": lambda n : setattr(self, 'invitations', n.get_collection_of_object_values(OrganizationInvitationResource)),
            "skipped": lambda n : setattr(self, 'skipped', n.get_collection_of_object_values(OrganizationSkippedInvitation)),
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
        writer.write_collection_of_object_values("invitations", self.invitations)
        writer.write_collection_of_object_values("skipped", self.skipped)
        writer.write_additional_data_value(self.additional_data)
    

