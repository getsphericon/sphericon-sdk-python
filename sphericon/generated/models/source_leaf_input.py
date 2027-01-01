from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .source_kind_test_input import SourceKindTestInput
    from .source_leaf_input_kind import SourceLeafInput_kind
    from .source_position import SourcePosition

@dataclass
class SourceLeafInput(BackedModel, Parsable):
    """
    A test of the kind of the Contact's first or last source (ADR 0425)
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The kind property
    kind: Optional[SourceLeafInput_kind] = None
    # The first source or the last
    position: Optional[SourcePosition] = None
    # What it asks of the source's kind
    test: Optional[SourceKindTestInput] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceLeafInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceLeafInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceLeafInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .source_kind_test_input import SourceKindTestInput
        from .source_leaf_input_kind import SourceLeafInput_kind
        from .source_position import SourcePosition

        from .source_kind_test_input import SourceKindTestInput
        from .source_leaf_input_kind import SourceLeafInput_kind
        from .source_position import SourcePosition

        fields: dict[str, Callable[[Any], None]] = {
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(SourceLeafInput_kind)),
            "position": lambda n : setattr(self, 'position', n.get_enum_value(SourcePosition)),
            "test": lambda n : setattr(self, 'test', n.get_object_value(SourceKindTestInput)),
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
        writer.write_enum_value("kind", self.kind)
        writer.write_enum_value("position", self.position)
        writer.write_object_value("test", self.test)
    

