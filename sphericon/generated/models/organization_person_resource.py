from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity_id import EntityId
    from .organization_membership_resource import OrganizationMembershipResource
    from .organization_person_invitation import OrganizationPersonInvitation
    from .organization_person_organization_role import OrganizationPersonOrganizationRole
    from .organization_person_resource_name import OrganizationPersonResource_name

@dataclass
class OrganizationPersonResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    One person of the Organization: everything they have in it, and nothing of another. A row with no`userId`, `organizationRole`, `memberships` or `invitations` is an address invited as a Billingmember, a role the console alone gives
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The person's address, which tells the rows apart
    email: Optional[str] = None
    # The Workspaces the person is invited to and has not joined
    invitations: Optional[list[OrganizationPersonInvitation]] = None
    # The Workspaces the person is in, the Deactivated Memberships among them
    memberships: Optional[list[OrganizationMembershipResource]] = None
    # The person's name; null for an address that is only invited
    name: Optional[OrganizationPersonResource_name] = None
    # The person's role in the Organization; null for most people
    organization_role: Optional[OrganizationPersonOrganizationRole] = None
    # The person's User id, which a Deactivation names; null for an address that is only invited
    user_id: Optional[EntityId] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationPersonResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationPersonResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationPersonResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity_id import EntityId
        from .organization_membership_resource import OrganizationMembershipResource
        from .organization_person_invitation import OrganizationPersonInvitation
        from .organization_person_organization_role import OrganizationPersonOrganizationRole
        from .organization_person_resource_name import OrganizationPersonResource_name

        from .entity_id import EntityId
        from .organization_membership_resource import OrganizationMembershipResource
        from .organization_person_invitation import OrganizationPersonInvitation
        from .organization_person_organization_role import OrganizationPersonOrganizationRole
        from .organization_person_resource_name import OrganizationPersonResource_name

        fields: dict[str, Callable[[Any], None]] = {
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "invitations": lambda n : setattr(self, 'invitations', n.get_collection_of_object_values(OrganizationPersonInvitation)),
            "memberships": lambda n : setattr(self, 'memberships', n.get_collection_of_object_values(OrganizationMembershipResource)),
            "name": lambda n : setattr(self, 'name', n.get_object_value(OrganizationPersonResource_name)),
            "organizationRole": lambda n : setattr(self, 'organization_role', n.get_enum_value(OrganizationPersonOrganizationRole)),
            "userId": lambda n : setattr(self, 'user_id', n.get_object_value(EntityId)),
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
        writer.write_str_value("email", self.email)
        writer.write_collection_of_object_values("invitations", self.invitations)
        writer.write_collection_of_object_values("memberships", self.memberships)
        writer.write_object_value("name", self.name)
        writer.write_enum_value("organizationRole", self.organization_role)
        writer.write_object_value("userId", self.user_id)
        writer.write_additional_data_value(self.additional_data)
    

