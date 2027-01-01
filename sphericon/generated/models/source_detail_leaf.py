from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .attribute_test import AttributeTest
    from .source_detail import SourceDetail
    from .source_detail_leaf_kind import SourceDetailLeaf_kind
    from .source_position import SourcePosition

@dataclass
class SourceDetailLeaf(AdditionalDataHolder, BackedModel, Parsable):
    """
    A test of one detail of the Contact's first or last source. A text test compares as on a Contactattribute. A detail the source does not give, and every detail of an unknown source, is a missingvalue: it fails every text test, `neq` included, and holds for `notSet`. `referrer` is the pagebefore the visit as the source keeps it: scheme, host and path, such as`https://news.example.com/post`.
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The detail tested
    detail: Optional[SourceDetail] = None
    # The kind property
    kind: Optional[SourceDetailLeaf_kind] = None
    # The first source or the last
    position: Optional[SourcePosition] = None
    # What it asks of the detail
    test: Optional[AttributeTest] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceDetailLeaf:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceDetailLeaf
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceDetailLeaf()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .attribute_test import AttributeTest
        from .source_detail import SourceDetail
        from .source_detail_leaf_kind import SourceDetailLeaf_kind
        from .source_position import SourcePosition

        from .attribute_test import AttributeTest
        from .source_detail import SourceDetail
        from .source_detail_leaf_kind import SourceDetailLeaf_kind
        from .source_position import SourcePosition

        fields: dict[str, Callable[[Any], None]] = {
            "detail": lambda n : setattr(self, 'detail', n.get_enum_value(SourceDetail)),
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(SourceDetailLeaf_kind)),
            "position": lambda n : setattr(self, 'position', n.get_enum_value(SourcePosition)),
            "test": lambda n : setattr(self, 'test', n.get_object_value(AttributeTest)),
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
        writer.write_enum_value("detail", self.detail)
        writer.write_enum_value("kind", self.kind)
        writer.write_enum_value("position", self.position)
        writer.write_object_value("test", self.test)
        writer.write_additional_data_value(self.additional_data)
    

