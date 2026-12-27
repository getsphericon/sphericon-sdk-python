from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class StoredWhatsAppButtonValue(AdditionalDataHolder, BackedModel, Parsable):
    """
    The suffix of one URL button, as stored
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The button's place among the template's buttons, from 0
    index: Optional[int] = None
    # The name of the URL's variable, empty for a numbered one
    parameter_name: Optional[str] = None
    # A Liquid expression appended to the button's URL. A full link here is tracked, and goes out as a short link, when the button's `tracksSuffix` is set
    suffix: Optional[str] = None
    # The button's URL as the template list gives it, with its variable
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> StoredWhatsAppButtonValue:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: StoredWhatsAppButtonValue
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return StoredWhatsAppButtonValue()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "index": lambda n : setattr(self, 'index', n.get_int_value()),
            "parameterName": lambda n : setattr(self, 'parameter_name', n.get_str_value()),
            "suffix": lambda n : setattr(self, 'suffix', n.get_str_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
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
        writer.write_int_value("index", self.index)
        writer.write_str_value("parameterName", self.parameter_name)
        writer.write_str_value("suffix", self.suffix)
        writer.write_str_value("url", self.url)
        writer.write_additional_data_value(self.additional_data)
    

