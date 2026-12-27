from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .result_matcher import ResultMatcher
    from .workspace_result_resource_counting import WorkspaceResultResource_counting

@dataclass
class WorkspaceResultResource(AdditionalDataHolder, BackedModel, Parsable):
    """
    A Result of the Workspace's Results list: a name and the Events it counts, such as a trial startedor a lesson finished
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Share (0-1) of the past counted while a new or changed matcher is counted over it: every figure of the Result is partial until this is null
    counting: Optional[WorkspaceResultResource_counting] = None
    # Creation timestamp
    created_at: Optional[datetime.datetime] = None
    # Unique identifier
    id: Optional[str] = None
    # The Events the Result counts
    matcher: Optional[ResultMatcher] = None
    # The name a report shows the Result under; unique within the list
    name: Optional[str] = None
    # The revision of the state this answer shows, which is also the `ETag` of a read or a write of this Result: an update names it in `If-Match`
    revision: Optional[int] = None
    # Last update timestamp
    updated_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkspaceResultResource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkspaceResultResource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WorkspaceResultResource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .result_matcher import ResultMatcher
        from .workspace_result_resource_counting import WorkspaceResultResource_counting

        from .result_matcher import ResultMatcher
        from .workspace_result_resource_counting import WorkspaceResultResource_counting

        fields: dict[str, Callable[[Any], None]] = {
            "counting": lambda n : setattr(self, 'counting', n.get_object_value(WorkspaceResultResource_counting)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "matcher": lambda n : setattr(self, 'matcher', n.get_object_value(ResultMatcher)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "revision": lambda n : setattr(self, 'revision', n.get_int_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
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
        writer.write_object_value("counting", self.counting)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_object_value("matcher", self.matcher)
        writer.write_str_value("name", self.name)
        writer.write_int_value("revision", self.revision)
        writer.write_datetime_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

