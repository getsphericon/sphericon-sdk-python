from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class WhatsAppVariable(BackedModel, Parsable):
    """
    The value of one variable of a template
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # The name the value is sent under, as the template list gives it: empty for a numbered variable, whose value goes by its place
    parameter_name: Optional[str] = None
    # What stands between the braces in the template's text, such as `1` or `first_name`
    placeholder: Optional[str] = None
    # A Liquid expression the value is rendered from
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppVariable:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppVariable
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppVariable()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "parameterName": lambda n : setattr(self, 'parameter_name', n.get_str_value()),
            "placeholder": lambda n : setattr(self, 'placeholder', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_str_value("parameterName", self.parameter_name)
        writer.write_str_value("placeholder", self.placeholder)
        writer.write_str_value("value", self.value)
    

