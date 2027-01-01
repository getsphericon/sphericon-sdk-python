from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .contact_source_kind import ContactSourceKind
    from .source_kind_state_test_kind import SourceKindStateTest_kind
    from .state_operator import StateOperator

@dataclass
class SourceKindStateTest(AdditionalDataHolder, BackedModel, Parsable):
    """
    A test of the kind of a Contact's source. eq holds where the source is of the kind `value`,neq where it is of another one. An unknown source (the Contact has none) fails both, so only thenegation of a group holds for it; a `direct` source is a kind like any other.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The kind property
    kind: Optional[SourceKindStateTest_kind] = None
    # Whether the kind is the value, or another
    operator: Optional[StateOperator] = None
    # The kind compared with
    value: Optional[ContactSourceKind] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceKindStateTest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceKindStateTest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceKindStateTest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact_source_kind import ContactSourceKind
        from .source_kind_state_test_kind import SourceKindStateTest_kind
        from .state_operator import StateOperator

        from .contact_source_kind import ContactSourceKind
        from .source_kind_state_test_kind import SourceKindStateTest_kind
        from .state_operator import StateOperator

        fields: dict[str, Callable[[Any], None]] = {
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(SourceKindStateTest_kind)),
            "operator": lambda n : setattr(self, 'operator', n.get_enum_value(StateOperator)),
            "value": lambda n : setattr(self, 'value', n.get_enum_value(ContactSourceKind)),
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
        writer.write_enum_value("operator", self.operator)
        writer.write_enum_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

