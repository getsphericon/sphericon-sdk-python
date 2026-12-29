from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .organization_person_role import OrganizationPersonRole
    from .organization_person_workspace import OrganizationPersonWorkspace
    from .timestamp import Timestamp

@dataclass
class OrganizationMembershipResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    A person's Membership in one Workspace of the Organization
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # When the person was deactivated there; null while they have access
    deactivated_at: Optional[Timestamp] = None
    # The Membership id, which a Role change names
    id: Optional[str] = None
    # The person's Role there
    role: Optional[OrganizationPersonRole] = None
    # A Workspace of the Organization, as a person's place names it
    workspace: Optional[OrganizationPersonWorkspace] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationMembershipResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationMembershipResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationMembershipResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .organization_person_role import OrganizationPersonRole
        from .organization_person_workspace import OrganizationPersonWorkspace
        from .timestamp import Timestamp

        from .organization_person_role import OrganizationPersonRole
        from .organization_person_workspace import OrganizationPersonWorkspace
        from .timestamp import Timestamp

        fields: dict[str, Callable[[Any], None]] = {
            "deactivatedAt": lambda n : setattr(self, 'deactivated_at', n.get_object_value(Timestamp)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "role": lambda n : setattr(self, 'role', n.get_enum_value(OrganizationPersonRole)),
            "workspace": lambda n : setattr(self, 'workspace', n.get_object_value(OrganizationPersonWorkspace)),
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
        writer.write_object_value("deactivatedAt", self.deactivated_at)
        writer.write_str_value("id", self.id)
        writer.write_enum_value("role", self.role)
        writer.write_object_value("workspace", self.workspace)
        writer.write_additional_data_value(self.additional_data)
    

