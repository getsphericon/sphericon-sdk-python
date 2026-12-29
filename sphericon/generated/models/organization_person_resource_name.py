from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .organization_person_resource_name_member1 import OrganizationPersonResource_nameMember1

@dataclass
class OrganizationPersonResource_name(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes OrganizationPersonResource_nameMember1, str
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type OrganizationPersonResource_nameMember1
    organization_person_resource_name_member1: Optional[OrganizationPersonResource_nameMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationPersonResource_name:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationPersonResource_name
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = OrganizationPersonResource_name()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .organization_person_resource_name_member1 import OrganizationPersonResource_nameMember1

            result.organization_person_resource_name_member1 = OrganizationPersonResource_nameMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .organization_person_resource_name_member1 import OrganizationPersonResource_nameMember1

        if self.organization_person_resource_name_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.organization_person_resource_name_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.string:
            writer.write_str_value(None, self.string)
        else:
            writer.write_object_value(None, self.organization_person_resource_name_member1)
    

