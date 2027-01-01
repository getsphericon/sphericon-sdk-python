from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_link_step import AdLinkStep

@dataclass
class AdLink(AdditionalDataHolder, BackedModel, Parsable):
    """
    The query parameters to paste into one ad platform, with the platform's own placeholders
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The field the step is about, in the platform's own words
    field: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The platform's name
    name: Optional[str] = None
    # What a person does with a link suffix in its ad platform
    step: Optional[AdLinkStep] = None
    # The suffix property
    suffix: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdLink:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdLink
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdLink()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_link_step import AdLinkStep

        from .ad_link_step import AdLinkStep

        fields: dict[str, Callable[[Any], None]] = {
            "field": lambda n : setattr(self, 'field', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "step": lambda n : setattr(self, 'step', n.get_enum_value(AdLinkStep)),
            "suffix": lambda n : setattr(self, 'suffix', n.get_str_value()),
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
        writer.write_str_value("field", self.field)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("step", self.step)
        writer.write_str_value("suffix", self.suffix)
        writer.write_additional_data_value(self.additional_data)
    

