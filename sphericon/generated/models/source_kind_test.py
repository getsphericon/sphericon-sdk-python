from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .presence_test import PresenceTest
    from .source_kind_state_test import SourceKindStateTest

@dataclass
class SourceKindTest(BackedModel, ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes PresenceTest, SourceKindStateTest
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Composed type representation for type PresenceTest
    presence_test: Optional[PresenceTest] = None
    # Composed type representation for type SourceKindStateTest
    source_kind_state_test: Optional[SourceKindStateTest] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceKindTest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceKindTest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        try:
            child_node = parse_node.get_child_node("kind")
            mapping_value = child_node.get_str_value() if child_node else None
        except AttributeError:
            mapping_value = None
        result = SourceKindTest()
        if mapping_value and mapping_value.casefold() == "presence".casefold():
            from .presence_test import PresenceTest

            result.presence_test = PresenceTest()
        elif mapping_value and mapping_value.casefold() == "text".casefold():
            from .source_kind_state_test import SourceKindStateTest

            result.source_kind_state_test = SourceKindStateTest()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .presence_test import PresenceTest
        from .source_kind_state_test import SourceKindStateTest

        if self.presence_test:
            return self.presence_test.get_field_deserializers()
        if self.source_kind_state_test:
            return self.source_kind_state_test.get_field_deserializers()
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.presence_test is not None:
            writer.write_object_value(None, self.presence_test)
        elif self.source_kind_state_test is not None:
            writer.write_object_value(None, self.source_kind_state_test)
    

