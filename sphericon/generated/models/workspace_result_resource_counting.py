from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .workspace_result_resource_counting_member1 import WorkspaceResultResource_countingMember1

@dataclass
class WorkspaceResultResource_counting(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes float, WorkspaceResultResource_countingMember1
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type float
    float: Optional[float] = None
    # Composed type representation for type WorkspaceResultResource_countingMember1
    workspace_result_resource_counting_member1: Optional[WorkspaceResultResource_countingMember1] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkspaceResultResource_counting:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkspaceResultResource_counting
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = WorkspaceResultResource_counting()
        if float_value := parse_node.get_float_value():
            result.float = float_value
        else:
            from .workspace_result_resource_counting_member1 import WorkspaceResultResource_countingMember1

            result.workspace_result_resource_counting_member1 = WorkspaceResultResource_countingMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .workspace_result_resource_counting_member1 import WorkspaceResultResource_countingMember1

        if self.workspace_result_resource_counting_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.workspace_result_resource_counting_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.float:
            writer.write_float_value(None, self.float)
        else:
            writer.write_object_value(None, self.workspace_result_resource_counting_member1)
    

