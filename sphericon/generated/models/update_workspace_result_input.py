from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .result_matcher_input import ResultMatcherInput

@dataclass
class UpdateWorkspaceResultInput(BackedModel, Parsable):
    """
    Request body for renaming a Result or changing what it counts
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The Events the Result counts, as when adding it. It replaces the whole matcher, its filterincluded: every past figure of the Result is then counted by the new one.
    matcher: Optional[ResultMatcherInput] = None
    # The name a report shows the Result under; unique within the list
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateWorkspaceResultInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateWorkspaceResultInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateWorkspaceResultInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .result_matcher_input import ResultMatcherInput

        from .result_matcher_input import ResultMatcherInput

        fields: dict[str, Callable[[Any], None]] = {
            "matcher": lambda n : setattr(self, 'matcher', n.get_object_value(ResultMatcherInput)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_object_value("matcher", self.matcher)
        writer.write_str_value("name", self.name)
    

