from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_split_result_path import AutomationSplitResultPath
    from .workspace_result_comparison import WorkspaceResultComparison

@dataclass
class AutomationSplitWorkspaceResult(AdditionalDataHolder, BackedModel, Parsable):
    """
    One Result of the Workspace's list over the paths of a Split (ADR 0404). It counts Events, notcredited clicks: the live Events the Result's matcher selects, by a person, that had their Contactwhen they were recorded, within the Conversion window after the enrollment left the Split,whatever the enrollment did afterwards. An Event loaded as history, one linked to its Contactlater and an order Event of the tracker count for no path, so the figure may differ from theSummary's
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Each path other than the first against it
    comparisons: Optional[list[WorkspaceResultComparison]] = None
    # Surrounding spaces are trimmed; a name empty then is refused (400)
    name: Optional[str] = None
    # The Split's paths in order, the control first
    paths: Optional[list[AutomationSplitResultPath]] = None
    # An id: a decimal string
    result_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationSplitWorkspaceResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationSplitWorkspaceResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationSplitWorkspaceResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_split_result_path import AutomationSplitResultPath
        from .workspace_result_comparison import WorkspaceResultComparison

        from .automation_split_result_path import AutomationSplitResultPath
        from .workspace_result_comparison import WorkspaceResultComparison

        fields: dict[str, Callable[[Any], None]] = {
            "comparisons": lambda n : setattr(self, 'comparisons', n.get_collection_of_object_values(WorkspaceResultComparison)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "paths": lambda n : setattr(self, 'paths', n.get_collection_of_object_values(AutomationSplitResultPath)),
            "resultId": lambda n : setattr(self, 'result_id', n.get_str_value()),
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
        writer.write_collection_of_object_values("comparisons", self.comparisons)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("paths", self.paths)
        writer.write_str_value("resultId", self.result_id)
        writer.write_additional_data_value(self.additional_data)
    

